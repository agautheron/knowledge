function r = calib_spectrale(lampe, noir, nominal, saturation, ctrl)
% CALIB_SPECTRALE  Calibration spectrale avec une lampe à raies Hg-Ar.
%
%   r = calib_spectrale()                         % données simulées
%   r = calib_spectrale(lampe, noir, nominal)     % vos spectres (vecteurs)
%   r = calib_spectrale(lampe, noir, nominal, saturation, ctrl)
%
% lampe, noir : spectres moyens (comptes par pixel) ; nominal : coefficients
% c0 c1 c2 c3 du fabricant ; ctrl : spectre d'un laser He-Ne (contrôle).
% Les longueurs d'onde sont celles dans l'AIR (tables NIST).

RAIES = [253.652 296.728 302.150 313.155 334.148 365.015 404.656 407.783 ...
         435.833 546.074 576.960 579.066 ...                          % Hg
         696.543 706.722 714.704 727.294 738.398 750.387 751.465 763.511 ...
         772.376 794.818 800.616 801.479 810.369 811.531 826.452 840.821 ...
         842.465 852.144 866.794 912.297 922.450];                    % Ar
HENE = 632.816;

if nargin == 0
    [lampe, noir, nominal, saturation, ctrl] = simule(RAIES, HENE);
else
    if nargin < 4, saturation = Inf; end
    if nargin < 5, ctrl = []; end
end
lampe = lampe(:); noir = noir(:); nominal = nominal(:).';

% 1) soustraction de l'obscurité et du fond, bruit robuste, détection des pics
y = lampe - noir;
y = y - movmedian(y, 61);            % fond continu lent
dy = diff(y);
bruit = 1.4826 * median(abs(dy - median(dy))) / sqrt(2);
k = 2:numel(y) - 1;
i = k(y(k) > y(k - 1) & y(k) >= y(k + 1) & y(k) > 10 * bruit);
sat = lampe(i) >= 0.95 * saturation;

% 2) centre sous-pixel et largeur à mi-hauteur (indices à partir de 0)
pix = zeros(numel(i), 1); fwhm = pix;
for m = 1:numel(i)
    [pix(m), fwhm(m)] = centre_largeur(y, i(m));
end

% 3) identification avec l'étalonnage nominal
lam = identifie(pix, fwhm, nominal, RAIES);
lam(sat(:)) = NaN;
ok = ~isnan(lam);

% 4) choix du degré par validation croisée
degres = 1:4; cv = zeros(size(degres));
P = pix(ok); L = lam(ok);
for n = degres
    e = zeros(numel(P), 1);
    for q = 1:numel(P)
        m = true(numel(P), 1); m(q) = false;
        e(q) = polyval(polyfit(P(m), L(m), n), P(q)) - L(q);
    end
    cv(n) = sqrt(mean(e .^ 2));
end
degre = find(cv <= 1.1 * min(cv), 1);
c = polyfit(P, L, degre);
res = L - polyval(c, P);
disp_nm = polyval(polyder(c), P);

r = struct('pix', pix, 'fwhm_pix', fwhm, 'lam', lam, 'ok', ok, ...
           'cv', cv, 'degre', degre, 'coef', fliplr(c), 'residus', res, ...
           'fwhm_nm', fwhm(ok) .* disp_nm);
fprintf('pics détectés : %d, raies retenues : %d, saturés : %d\n', ...
        numel(pix), sum(ok), sum(sat));
fprintf('validation croisée (nm) : %s\n', mat2str(cv, 4));
fprintf('degré retenu : %d\n', degre);
fprintf('coefficients c0..cn : %s\n', sprintf('%.6e ', r.coef));
fprintf('résidus : écart quadratique moyen %.1f pm, max %.1f pm\n', ...
        1e3 * std(res, 1), 1e3 * max(abs(res)));
fprintf('résolution (FWHM) : %.2f nm (de %.2f à %.2f)\n', ...
        median(r.fwhm_nm), min(r.fwhm_nm), max(r.fwhm_nm));
if ~isempty(ctrl)
    yc = ctrl(:) - noir;
    [~, kc] = max(yc);
    pc = centre_largeur(yc, kc);
    r.controle = polyval(c, pc) - HENE;
    fprintf('contrôle He-Ne : écart %+.1f pm\n', 1e3 * r.controle);
end
end

function [centre, largeur] = centre_largeur(y, i)
% i : indice MATLAB (à partir de 1) ; résultats en pixels à partir de 0
v = log(max(y(i - 1:i + 1), 1e-9));
centre = (i - 1) + 0.5 * (v(1) - v(3)) / (v(1) - 2 * v(2) + v(3));
demi = y(i) / 2;
g = i; while g > 1 && y(g) > demi, g = g - 1; end
d = i; while d < numel(y) && y(d) > demi, d = d + 1; end
xg = g + (demi - y(g)) / (y(g + 1) - y(g));
xd = d - 1 + (y(d - 1) - demi) / (y(d - 1) - y(d));
largeur = xd - xg;
end

function lam = identifie(pix, fwhm, nominal, RAIES)
cn = fliplr(nominal);                        % ordre de polyval
lam0 = polyval(cn, pix);
[~, j] = min(abs(lam0 - RAIES), [], 2);
d = RAIES(j).' - lam0;
dec = median(d(abs(d) < 3));
lam1 = lam0 + dec;
w = fwhm .* polyval(polyder(cn), pix);       % largeur en nm
lam = NaN(numel(pix), 1);
for m = 1:numel(pix)
    [dm, j] = min(abs(RAIES - lam1(m)));
    voisines = sum(abs(RAIES - RAIES(j)) < 2 * w(m)) - 1;
    if dm < max(0.5 * w(m), 0.3) && voisines == 0
        lam(m) = RAIES(j);
    end
end
end

function [lampe, noir, nominal, sat, ctrl] = simule(RAIES, HENE)
% Spectre Hg-Ar simulé, 2048 pixels, résolution 1.2 nm.
rng(1);
p = (0:2047).';
vrai = [190.0 0.4302 -1.6e-5 -2.0e-9];
nominal = vrai + [1.2 -2e-4 0 0];
lam = polyval(fliplr(vrai), p);
A = [3e3 8e2 5e2 1.5e3 3e2 2.5e3 6e3 6e2 1.5e4 4.8e4 4e3 4.5e3 3e3 2.5e3 ...
     5e2 1.2e3 2.5e3 6e3 4e3 1.2e4 4e3 3e3 4e3 2.5e3 5e3 1.2e4 4e3 2.5e3 ...
     6e3 2e3 8e2 9e3 3e3];
sig = 1.2 / 2.3548; sat = 60000;
noir = 1500 + 3 * randn(2048, 1);
spec = zeros(2048, 1);
for m = 1:numel(RAIES)
    spec = spec + A(m) * exp(-0.5 * ((lam - RAIES(m)) / sig) .^ 2);
end
spec = spec + 0.002 * max(spec) * exp(-0.5 * ((lam - 600) / 200) .^ 2);
lampe = min(noir + spec + sqrt(spec / 2) .* randn(2048, 1) + 8 * randn(2048, 1), sat);
ctrl = noir + 2e4 * exp(-0.5 * ((lam - HENE) / sig) .^ 2) + 8 * randn(2048, 1);
end
