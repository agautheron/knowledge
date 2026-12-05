% COMPARE_CW  Comparer MCX (mcxlab) et Redbird en régime continu.
%
% Mêmes étapes que compare_cw.py :
%   1. maillage tétraédrique sur la grille de voxels de MCX (grille_tetra) ;
%   2. Redbird : fluence aux nœuds, moyenne par voxel, R = phi(z=0)/(2A) ;
%   3. MCX : fluence intégrée sur les portes, réflectance des photons
%      détectés (mcxcwdref) ;
%   4. rapports MCX / Redbird.
% Demande Redbird et iso2mesh dans le chemin ; mcxlab (GPU) pour l'étape 3.
% La partie MCX n'a pas pu être exécutée lors de la rédaction de ces notes.

% --- paramètres communs ---------------------------------------------------
nx = 60; ny = 60; nz = 30;              % voxels de 1 mm
mua = 0.01; musp = 1; g = 0.9; nin = 1.37;
mus = musp / (1 - g);                   % MCX veut mu_s et g
c = nx / 2;
rho = (5:25)';
Reff = rbgetreff(nin, 1);
A = (1 + Reff) / (1 - Reff);
ltr = 1 / (mua + musp);

% solution de diffusion semi-infinie (source à z0 = l_tr, image à -z0-2zb)
D = 1 / (3 * (mua + musp));  zb = 2 * D * A;  mueff = sqrt(mua / D);
phi_inf = @(r, z) (exp(-mueff * sqrt(r.^2 + (z - ltr).^2)) ./ sqrt(r.^2 + (z - ltr).^2) ...
    - exp(-mueff * sqrt(r.^2 + (z + ltr + 2*zb).^2)) ./ sqrt(r.^2 + (z + ltr + 2*zb).^2)) ...
    / (4 * pi * D);

% --- 1. Redbird -----------------------------------------------------------
[node, elem, seg] = grille_tetra(nx, ny, nz, 1);
cfg = struct('node', node, 'elem', elem, 'seg', seg, ...
    'prop', [0 0 1 1; mua musp 0 nin], ...      % [mua mus' g n], ligne 1 = extérieur
    'srcpos', [c c 0], 'srcdir', [0 0 1], ...
    'detpos', [c + rho, c + 0*rho, 0*rho], 'detdir', [0 0 1], 'omega', 0);
[cfg, sd] = rbmeshprep(cfg);            % enfonce source et détecteurs de l_tr
[det_rb, phi] = rbrunforward(cfg);
det_rb = det_rb(:);

% (a) valeur au détecteur = fluence à z = l_tr
ratio_det = det_rb ./ phi_inf(rho, ltr);
% (b) réflectance de surface
surf = abs(node(:, 2) - c) < 1e-9 & abs(node(:, 3)) < 1e-9;
[xs, o] = sort(node(surf, 1) - c);
ps = phi(surf);  ps = ps(o);
R_rb = interp1(xs, ps, rho) / (2 * A);
% (c) moyenne des 8 coins de chaque voxel
P = reshape(phi(:, 1), nz + 1, ny + 1, nx + 1);  % z le plus rapide
P = permute(P, [3 2 1]);                         % -> P(x, y, z)
phi_vox = (P(1:end-1, 1:end-1, 1:end-1) + P(2:end, 1:end-1, 1:end-1) ...
         + P(1:end-1, 2:end, 1:end-1) + P(2:end, 2:end, 1:end-1) ...
         + P(1:end-1, 1:end-1, 2:end) + P(2:end, 1:end-1, 2:end) ...
         + P(1:end-1, 2:end, 2:end) + P(2:end, 2:end, 2:end)) / 8;

disp('  rho   det_RB/ana(l_tr)');
disp([rho(1:5:end), ratio_det(1:5:end)]);

% --- 2. MCX (GPU) ---------------------------------------------------------
if ~exist('mcxlab', 'file')
    disp('mcxlab absent : partie MCX sautée'); return;
end
clear mcx
mcx.nphoton = 1e8;
mcx.vol = uint8(ones(nx, ny, nz));
mcx.prop = [0 0 1 1; mua mus g nin];
mcx.srcpos = [c c 0];  mcx.srcdir = [0 0 1];
mcx.issrcfrom0 = 1;                     % voxel (i,j,k) = [i,i+1]x... (i à partir de 0)
mcx.tstart = 0;  mcx.tend = 2e-8;  mcx.tstep = 2e-8;   % 20 ns, une porte
mcx.isreflect = 1;                      % Fresnel, comme R_eff
mcx.outputtype = 'flux';                % taux de fluence par porte
mcx.detpos = [c + rho, c + 0*rho, 0*rho, ones(size(rho))];
mcx.savedetflag = 'dp';
mcx.gpuid = 1;  mcx.autopilot = 1;  mcx.seed = 1648335518;

[flux, detp] = mcxlab(mcx);
phi_mcx = sum(flux.data, 4) * mcx.tstep;   % fluence CW (1/mm^2)
R_mcx = mcxcwdref(detp, mcx);

for k = [0 5]
    fprintf('couche k = %d (z = %.1f mm), MCX / Redbird :\n', k, k + 0.5);
    disp((phi_mcx(c + 1 + rho, c + 1, k + 1) ./ phi_vox(c + 1 + rho, c + 1, k + 1))');
end
disp('réflectance MCX / Redbird :'); disp((R_mcx(:) ./ R_rb)');
