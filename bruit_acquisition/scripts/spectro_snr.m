function [R, uR, K] = spectro_snr(lam, D, W, S, R_ref)
% SPECTRO_SNR  Bruit d'un spectromètre et incertitude sur une réflectance.
%
%   [R, uR, K] = spectro_snr(lam, D, W, S, R_ref)
%
%   D, W, S : N spectres (N x n_pixels) d'obscurité, de la référence
%             (blanc) et de l'échantillon, au même temps d'intégration.
%   R_ref   : réflectance de la référence (1 par défaut).
%
%   R = (S - D) ./ (W - D) * R_ref, avec son incertitude-type uR propagée
%   pixel par pixel ; K est le gain de conversion (DN/e-) tiré de la
%   courbe de transfert photonique pixel par pixel.
%   Sans argument, s'exécute sur des spectres simulés.

demo = nargin == 0;
if demo
    [lam, D, W, S, R_vrai] = spectres_simules(16, 0.15, 12, 500);
    R_ref = 1;
elseif nargin < 5
    R_ref = 1;
end

[d, sd, ud] = stats(D);
[w, sw, uw] = stats(W);
[s, ~, us] = stats(S);
num = s - d; den = w - d;
R = num ./ den * R_ref;
dRs = R_ref ./ den;
dRw = -R_ref * num ./ den.^2;
dRd = R_ref * (num - den) ./ den.^2;
uR = sqrt((dRs .* us).^2 + (dRw .* uw).^2 + (dRd .* ud).^2);

% Courbe de transfert pixel par pixel : droite passant par l'origine
x = w - d; y = sw.^2 - sd.^2;
ok = x > 0.05 * max(x);
K = sum(x(ok) .* y(ok)) / sum(x(ok).^2);

snr = R ./ uR;
[smin, imin] = min(snr);
fprintf('K = %.3g DN/e-\n', K);
fprintf('SNR de R : médiane %.3g, min %.3g à %.0f nm\n', ...
        median(snr), smin, lam(imin));

if demo
    fprintf('écart normalisé |R - R_vrai| / u : moyenne %.2f (attendu ~0.8)\n', ...
            mean(abs(R - R_vrai) ./ uR));
else
    figure('Position', [100 100 1200 340]);
    subplot(1, 3, 1);
    plot(lam, d, lam, w, lam, s);
    xlabel('\lambda (nm)'); ylabel('signal (DN)');
    legend('obscurité', 'référence', 'échantillon');
    subplot(1, 3, 2);
    plot(lam, R, lam, R - 2*uR, ':', lam, R + 2*uR, ':');
    xlabel('\lambda (nm)'); ylabel('R (\pm 2u)');
    subplot(1, 3, 3);
    plot(x, y, '.', [0 max(x)], K * [0 max(x)], 'k-');
    xlabel('moyenne (DN)'); ylabel('variance (DN^2)');
    title(sprintf('K = %.3g DN/e^-', K));
end
end


function [m, s, u] = stats(pile)
% Moyenne, écart-type et erreur standard par pixel (colonnes).
pile = double(pile);
N = size(pile, 1);
m = mean(pile, 1);
s = std(pile, 0, 1);
u = s / sqrt(N);
end


function [lam, D, W, S, R_vrai] = spectres_simules(N, K, sigma_r, offset)
% Spectromètre simulé : lampe halogène, capteur silicium.
rng(0);
lam = linspace(400, 1000, 1024);
lampe = exp(-((lam - 720) / 230).^2);
qe = max(sin(pi * (lam - 350) / 750), 0);
e_ref = 60000 * lampe .* qe;
R_vrai = 0.2 + 0.5 ./ (1 + exp(-(lam - 650) / 25));
acq = @(e) round(K * (offset / K + repmat(e, N, 1) ...
        + sqrt(repmat(e, N, 1)) .* randn(N, numel(lam)) ...
        + sigma_r * randn(N, numel(lam))));
D = acq(0 * e_ref);
W = acq(e_ref);
S = acq(e_ref .* R_vrai);
end
