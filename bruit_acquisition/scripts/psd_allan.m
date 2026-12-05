function [f, s_i, tau, sig_a] = psd_allan(v, fs, Rf, I_ph, R, bande)
% PSD_ALLAN  Bruit d'une photodiode suivie d'un amplificateur transimpédance.
%
%   [f, s_i, tau, sig_a] = psd_allan(v, fs, Rf, I_ph, R, bande)
%
%   v     : tension de sortie enregistrée (V), échantillonnée à fs (Hz)
%   Rf    : résistance de contre-réaction (ohm)
%   I_ph  : photocourant moyen (A), pour comparer à la théorie ([] sinon)
%   R     : sensibilité de la photodiode (A/W), pour la NEP ([] sinon)
%   bande : [f1 f2] bande d'intégration du bruit (Hz)
%
%   Renvoie la densité de bruit ramenée en courant d'entrée s_i (A/rtHz)
%   et la déviation d'Allan sig_a (V) en fonction de tau (s).
%   Sans argument, s'exécute sur un signal simulé.
%   N'utilise aucune boîte à outils (Welch codé ci-dessous).

q = 1.602e-19; kB = 1.381e-23; T = 295;
if nargin == 0
    fs = 1e4; Rf = 1e6; I_ph = 100e-9; R = 0.35; bande = [10 1e3];
    v = signal_simule(fs, 200, Rf, I_ph);
    trace = false;
else
    if nargin < 4, I_ph = []; end
    if nargin < 5, R = []; end
    if nargin < 6, bande = [10 1e3]; end
    trace = true;
end
v = v(:);

[f, s_v] = welch(v, fs, 2^14);
s_i = s_v / Rf;
m = f >= bande(1) & f <= bande(2);
sig_bande = sqrt(trapz(f(m), s_i(m).^2));
plancher = median(s_i(f > 1e3 & f < 5e3));
[tau, sig_a] = allan(v, fs, 40);
[sig_min, i_opt] = min(sig_a);

fprintf('bruit en courant sur %g-%g Hz : %.3g A rms\n', bande, sig_bande);
fprintf('plancher blanc (médiane 1-5 kHz) : %.3g A/rtHz\n', plancher);
if ~isempty(R)
    fprintf('NEP (plancher blanc) : %.3g W/rtHz\n', plancher / R);
end
fprintf('tau optimal : %.3g s, sigma_Allan min = %.3g V\n', tau(i_opt), sig_min);
if ~isempty(I_ph)
    sh = sqrt(2 * q * I_ph); jo = sqrt(4 * kB * T / Rf);
    fprintf('théorie : grenaille %.3g A/rtHz, Johnson %.3g A/rtHz\n', sh, jo);
end

if trace
    figure('Position', [100 100 1000 350]);
    subplot(1, 2, 1);
    loglog(f, s_i);
    xlabel('f (Hz)'); ylabel('bruit en courant (A/\surdHz)');
    subplot(1, 2, 2);
    loglog(tau, sig_a, 'o-');
    xlabel('\tau (s)'); ylabel('déviation d''Allan (V)');
end
end


function [f, s] = welch(v, fs, nseg)
% Densité spectrale unilatérale (V/rtHz) : segments recouvrants de 50 %,
% fenêtre de Hann, tendance linéaire retirée sur chaque segment.
nseg = min(nseg, numel(v));
w = 0.5 - 0.5 * cos(2 * pi * (0:nseg-1)' / nseg);
pas = nseg / 2;
nb = floor((numel(v) - nseg) / pas) + 1;
P = zeros(nseg/2 + 1, 1);
x = (0:nseg-1)';
for k = 1:nb
    seg = v((k-1)*pas + (1:nseg));
    c = polyfit(x, seg, 1);
    X = fft((seg - polyval(c, x)) .* w);
    P = P + abs(X(1:nseg/2+1)).^2;
end
P = P / (nb * fs * sum(w.^2));
P(2:end-1) = 2 * P(2:end-1);
f = (1:nseg/2)' * fs / nseg;
s = sqrt(P(2:end));
end


function [tau, sig] = allan(v, fs, n_tau)
% Déviation d'Allan non recouvrante.
N = numel(v);
m = unique(round(logspace(0, log10(floor(N/4)), n_tau)));
tau = zeros(numel(m), 1); sig = tau;
for i = 1:numel(m)
    k = m(i); n = floor(N / k);
    moy = mean(reshape(v(1:n*k), k, n), 1);
    tau(i) = k / fs;
    sig(i) = sqrt(0.5 * mean(diff(moy).^2));
end
end


function v = signal_simule(fs, duree, Rf, I_ph)
% Sortie d'un TIA : bruit blanc (grenaille + Johnson), bruit 1/f, dérive.
rng(0);
q = 1.602e-19; kB = 1.381e-23;
n = round(fs * duree);
dens = sqrt(2 * q * I_ph + 4 * kB * 295 / Rf);
blanc = dens * Rf * sqrt(fs / 2) * randn(n, 1);
X = fft(randn(n, 1));
fr = [0:floor(n/2), -ceil(n/2)+1:-1]' * fs / n;
X(2:end) = X(2:end) ./ sqrt(abs(fr(2:end)));
X(1) = 0;
rose = real(ifft(X));
rose = 3e-6 * rose / std(rose);
t = (0:n-1)' / fs;
v = I_ph * Rf + blanc + rose + 1e-7 * t;
end
