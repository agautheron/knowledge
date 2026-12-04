function res = emva_analyse(mu_p, paires_eclairees, paires_obscurite, trace)
% EMVA_ANALYSE  Caractérisation du bruit d'une caméra (inspirée EMVA 1288).
%
%   res = emva_analyse(mu_p, paires_eclairees, paires_obscurite)
%
%   mu_p             : vecteur du nombre moyen de photons par pixel
%   paires_eclairees : cellule {k} = {imgA, imgB}, deux images éclairées
%   paires_obscurite : cellule {k} = {imgA, imgB}, deux images d'obscurité
%
%   Sans argument, la fonction s'exécute sur une caméra simulée, ce qui
%   permet de vérifier l'analyse avant de l'appliquer à de vraies images.
%
%   Le nombre de photons se calcule avec photons_par_pixel(E, A, t, lambda).

if nargin == 0
    [mu_p, paires_eclairees, paires_obscurite] = demo_donnees();
    trace = false;
elseif nargin < 4
    trace = true;
end
mu_p = mu_p(:);

n = numel(mu_p);
mu_y = zeros(n, 1); var_y = mu_y; mu_d = mu_y; var_d = mu_y;
for k = 1:n
    [mu_y(k), var_y(k)] = moyenne_variance(paires_eclairees{k}{1}, ...
                                           paires_eclairees{k}{2});
    [mu_d(k), var_d(k)] = moyenne_variance(paires_obscurite{k}{1}, ...
                                           paires_obscurite{k}{2});
end

% Gain K : pente de la variance en fonction du signal, zone linéaire
s = mu_y - mu_d;
v = var_y - var_d;
[~, i_sat] = max(v);
s_sat = s(i_sat);
zone = (s > 0) & (s <= 0.7 * s_sat);
p = polyfit(s(zone), v(zone), 1);
K = p(1);

% Rendement quantique : pente du signal en fonction des photons
p = polyfit(mu_p(zone), s(zone), 1);
eta = p(1) / K;

% Bruit d'obscurité en électrons (quantification retirée)
sigma_d = sqrt(max(median(var_d) - 1/12, 0)) / K;
mu_e_sat = s_sat / K;

res = struct('K', K, 'eta', eta, 'sigma_d', sigma_d, ...
             'mu_e_sat', mu_e_sat, ...
             'dynamique_dB', 20 * log10(mu_e_sat / sigma_d), ...
             'seuil_photons', sigma_d / eta);
disp(res)

if trace
    snr = s ./ sqrt(var_y);
    figure('Position', [100 100 1100 330]);
    subplot(1, 3, 1);
    plot(mu_p, s, 'o');
    xlabel('\mu_p (photons)'); ylabel('\mu_y - \mu_{y,d} (DN)');
    title('Sensibilité');
    subplot(1, 3, 2);
    plot(s, v, 'o'); hold on;
    x = linspace(0, s_sat, 50);
    plot(x, K * x, '-');
    xlabel('\mu_y - \mu_{y,d} (DN)'); ylabel('\sigma_y^2 - \sigma_{y,d}^2');
    title(sprintf('PTC, K = %.3f DN/e^-', K));
    subplot(1, 3, 3);
    m = mu_p > 0;
    loglog(mu_p(m), snr(m), 'o'); hold on;
    pp = logspace(log10(min(mu_p(m))), log10(max(mu_p)), 100);
    loglog(pp, eta * pp ./ sqrt(sigma_d^2 + 1/(12*K^2) + eta * pp), '-');
    xlabel('\mu_p (photons)'); ylabel('SNR'); legend('mesure', 'modèle');
    title('SNR');
end
end


function [mu, v] = moyenne_variance(a, b)
% Moyenne spatiale et variance temporelle à partir d'une paire d'images.
% La différence a - b élimine le bruit spatial fixe.
a = double(a); b = double(b);
mu = 0.5 * (mean(a(:)) + mean(b(:)));
v = 0.5 * mean((a(:) - b(:)).^2) - 0.25 * (mean(a(:)) - mean(b(:)))^2;
end


function [mu_p, ecl, obs] = demo_donnees()
mu_p = [0, logspace(log10(5), log10(1.5e4), 30)];
ecl = cell(numel(mu_p), 1);
obs = ecl;
rng(0);
for k = 1:numel(mu_p)
    ecl{k} = {camera_simulee(mu_p(k)), camera_simulee(mu_p(k))};
    obs{k} = {camera_simulee(0), camera_simulee(0)};
end
end


function y = camera_simulee(mu_p)
% Caméra simulée : K = 0.42 DN/e-, eta = 0.55, sigma_d = 7 e-,
% saturation 4000 e-, PRNU 0.8 %, DSNU 2 e-, 12 bits.
K = 0.42; eta = 0.55; sigma_d = 7; mu_d = 60; sat = 4000; n = 256;
persistent g off
if isempty(g)
    s = rng; rng(1);
    g = 1 + 0.008 * randn(n);
    off = 2 * randn(n);
    rng(s);
end
lam = eta * mu_p * g;
% Poisson approché par une gaussienne au-delà de 50 électrons, pour ne pas
% dépendre de la Statistics Toolbox (poissrnd)
e = round(lam + sqrt(lam) .* randn(n));
petit = lam < 50;
e(petit) = poisson_petit(lam(petit));
e = min(max(e, 0), sat);
y = K * (mu_d + off + e + sigma_d * randn(n));
y = min(max(round(y), 0), 2^12 - 1);
end


function k = poisson_petit(lam)
% Tirage de Poisson par la méthode de Knuth (lam petit).
k = zeros(size(lam));
L = exp(-lam);
p = rand(size(lam));
actif = p > L;
while any(actif)
    k(actif) = k(actif) + 1;
    p(actif) = p(actif) .* rand(nnz(actif), 1);
    actif = p > L;
end
end
