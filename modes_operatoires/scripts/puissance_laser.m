function r = puissance_laser(bal, sta)
% PUISSANCE_LASER  Calibration en puissance d'un laser : consigne -> P.
%
%   r = puissance_laser()            % données simulées
%   r = puissance_laser(bal, sta)    % bal = [consigne sens P_mW] par lecture
%                                    % sta = [t_s P_mW] (consigne fixe), ou []
% sens = +1 en montée, -1 en descente. Voir puissance_laser.py pour le détail.

% Incertitudes types relatives (k = 1) du puissance-mètre : à remplacer par
% celles du certificat d'étalonnage et de la notice.
U_ETALONNAGE = 0.025; U_LONGUEUR_ONDE = 0.01; U_LINEARITE = 0.005;

if nargin == 0
    [bal, sta] = simule();
elseif nargin < 2
    sta = [];
end
consigne = bal(:, 1); sens = bal(:, 2); P = bal(:, 3);

% 1) moyennes par consigne et par sens
[x, Pu, su, n] = moyennes(consigne(sens > 0), P(sens > 0));
[xd, Pd] = moyennes(consigne(sens < 0), P(sens < 0));
Pd = interp1(xd, Pd, x);

% 2) droite au-dessus du seuil, ajustée entre 10 et 50 % de Pmax
m = Pu > 0.1 * max(Pu) & Pu < 0.5 * max(Pu);
c = polyfit(x(m), Pu(m), 1);
eta = c(1); xth = -c(2) / c(1);
a = Pu > 0.1 * max(Pu);
res = Pu(a) - polyval(c, x(a));
fprintf('seuil x_th = %.2f, pente eta = %.4f mW/unité de consigne\n', xth, eta);
fprintf('écart à la droite : max %.3f mW (%.2f %% de Pmax)\n', ...
        max(abs(res)), 100 * max(abs(res)) / max(Pu));
fprintf('hystérésis montée/descente : max %.2f %%\n', ...
        100 * max(abs(Pu(a) - Pd(a)) ./ Pu(a)));
rep = median(su(a) ./ sqrt(n(a)) ./ Pu(a));
fprintf('répétabilité (écart-type de la moyenne) : %.3f %%\n', 100 * rep);

% 3) consigne pour une puissance visée
if any(diff(Pu) <= 0), error('courbe non monotone : réduire la gamme'); end
Pvise = 0.5 * max(Pu);
xv = interp1(Pu, x, Pvise);
fprintf('consigne pour %.1f mW : %.2f\n', Pvise, xv);

% 4) stabilité
stab = 0;
if ~isempty(sta)
    t = sta(:, 1); Ps = sta(:, 2); dt = median(diff(t));
    p = polyfit(t / 3600, Ps, 1);
    fprintf('dérive : %+.2f %%/h\n', 100 * p(1) / mean(Ps));
    tau = [1 10 60 300 600];
    ad = allan(Ps, round(tau / dt)) / mean(Ps);
    for k = 1:numel(tau)
        fprintf('  Allan, tau = %4d s : %.3f %%\n', tau(k), 100 * ad(k));
    end
    stab = ad(tau == 60);
end

% 5) bilan d'incertitude
noms = {'étalonnage du capteur', 'réglage de longueur d''onde', ...
        'linéarité du capteur', 'répétabilité (N lectures)', ...
        'zéro et dérive du zéro', 'stabilité du laser'};
u = [U_ETALONNAGE U_LONGUEUR_ONDE U_LINEARITE rep 0 stab] * Pvise;
u(5) = 0.003;                                   % zéro : 3 µW
uc = sqrt(sum(u .^ 2));
fprintf('\nbilan d''incertitude à %.1f mW (k = 1) :\n', Pvise);
for k = 1:numel(u)
    fprintf('  %-30s %.3f mW\n', noms{k}, u(k));
end
fprintf('  %-30s %.3f mW (%.1f %%)\n', 'incertitude composée', uc, 100 * uc / Pvise);
fprintf('  incertitude élargie (k = 2)    %.3f mW (%.1f %%)\n', 2 * uc, 200 * uc / Pvise);
r = struct('x', x, 'P_montee', Pu, 'P_descente', Pd, 'eta', eta, ...
           'x_th', xth, 'consigne_visee', xv, 'u', u, 'uc', uc);
end

function [x, moy, et, n] = moyennes(c, P)
x = unique(c);
moy = zeros(size(x)); et = moy; n = moy;
for k = 1:numel(x)
    v = P(c == x(k));
    moy(k) = mean(v); et(k) = std(v); n(k) = numel(v);
end
end

function a = allan(y, mlist)
a = zeros(size(mlist));
for q = 1:numel(mlist)
    m = mlist(q); k = floor(numel(y) / m);
    b = mean(reshape(y(1:k * m), m, k), 1);
    a(q) = sqrt(0.5 * mean(diff(b) .^ 2));
end
end

function [bal, sta] = simule()
% Diode laser : seuil 30 mA, 0.80 mW/mA, saturation thermique douce.
randn('seed', 2);
x = (0:5:120).';
bal = [];
for s = [1 -1]
    xs = x; if s < 0, xs = flipud(x); end
    for v = xs.'
        if v > 30
            vrai = 0.8 * (v - 30) * (1 - 0.0012 * (v - 30));
        else
            vrai = 0.004 * v;
        end
        vrai = vrai * (1 + 0.004 * (s < 0));
        Pl = vrai * (1 + 0.003 * randn(10, 1)) + 0.002 * randn(10, 1);
        bal = [bal; repmat([v s], 10, 1) Pl]; %#ok<AGROW>
    end
end
t = (0:3599).';
derive = 50 * (1 + 0.004 * t / 3600);
sta = [t, derive .* (1 + 0.002 * randn(size(t))) + 0.05 * cumsum(randn(size(t))) / 60];
end
