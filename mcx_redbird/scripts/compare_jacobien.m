% COMPARE_JACOBIEN  Jacobiens en absorption de MCX et de Redbird.
%
% Mêmes étapes que compare_jacobien.py :
%   1. Redbird : J = dM/dmua (une ligne par paire), contrôlé par différence
%      finie et par la règle de somme  sum(J)/M = d ln M/d mua = -<L> ;
%   2. jacobien relatif par voxel (format MCX) ;
%   3. MCX : rejeu des photons détectés, remis dans l'ordre de Redbird.
% La partie MCX n'a pas pu être exécutée lors de la rédaction de ces notes.

nx = 40; ny = 40; nz = 20;
mua = 0.01; musp = 1; g = 0.9; nin = 1.37;
c = nx / 2;
src = [c-5 c 0; c-5 c-5 0];                 % Ns = 2
det = [c+5 c 0; c+10 c 0; c+5 c+5 0];       % Nd = 3
Ns = size(src, 1);  Nd = size(det, 1);

[node, elem, seg] = grille_tetra(nx, ny, nz, 1);
base = struct('node', node, 'elem', elem, 'seg', seg, 'srcpos', src, ...
    'srcdir', [0 0 1], 'detpos', det, 'detdir', [0 0 1], 'omega', 0);

% --- 1. Redbird -------------------------------------------------------------
cfg = base;  cfg.prop = [0 0 1 1; mua musp 0 nin];
[cfg, sd] = rbmeshprep(cfg);
[detval, phi] = rbrunforward(cfg);           % detval : Nd x Ns
J = rbjac(sd, phi, cfg.deldotdel, cfg.elem, cfg.evol);
% sd : [source, colonne de phi (Ns + d), actif], indices à partir de 1 ;
% lignes de J dans l'ordre de sd (source la plus rapide)
s_ = sd(:, 1);  d_ = sd(:, 2) - Ns;
M = detval(sub2ind(size(detval), d_, s_));
somme = sum(J, 2) ./ M;

cfg2 = base;  cfg2.prop = [0 0 1 1; 1.01*mua musp 0 nin];
cfg2 = rbmeshprep(cfg2);
detval2 = rbrunforward(cfg2);
M2 = detval2(sub2ind(size(detval2), d_, s_));
df = (log(M2) - log(M)) / (0.01 * mua);
disp('  [s d] sum(J)/M  diff. finie (mm)');
disp([s_, d_, somme, df]);

% --- 2. densité relative par voxel -----------------------------------------
dens = J ./ (M * cfg.nvol(:)');              % 1/mm^3 par paire
Jvox = zeros(size(J, 1), nx, ny, nz);
for p = 1:size(J, 1)
    P = permute(reshape(dens(p, :), nz + 1, ny + 1, nx + 1), [3 2 1]);
    Jvox(p, :, :, :) = (P(1:end-1, 1:end-1, 1:end-1) + P(2:end, 1:end-1, 1:end-1) ...
        + P(1:end-1, 2:end, 1:end-1) + P(2:end, 2:end, 1:end-1) ...
        + P(1:end-1, 1:end-1, 2:end) + P(2:end, 1:end-1, 2:end) ...
        + P(1:end-1, 2:end, 2:end) + P(2:end, 2:end, 2:end)) / 8;
end

% --- 3. MCX : rejeu ('wl' = poids x chemins partiels par voxel) -------------
% d ln M/d mua_j = -wl_j / W : on impose la somme -<L> calculée sur les
% photons détectés, et l'on compare la FORME du jacobien.
if ~exist('mcxlab', 'file')
    disp('mcxlab absent : partie MCX sautée'); return;
end
clear mcx
mcx.nphoton = 1e8;
mcx.vol = uint8(ones(nx, ny, nz));
mcx.prop = [0 0 1 1; mua musp/(1-g) g nin];
mcx.srcdir = [0 0 1];  mcx.issrcfrom0 = 1;
mcx.tstart = 0;  mcx.tend = 1e-8;  mcx.tstep = 1e-8;  mcx.isreflect = 1;
mcx.detpos = [det, ones(Nd, 1)];
mcx.savedetflag = 'dp';  mcx.issaveseed = 1;  mcx.gpuid = 1;  mcx.autopilot = 1;
Jmcx = zeros(Ns * Nd, nx, ny, nz);  Lmcx = zeros(Ns * Nd, 1);
for s = 1:Ns
    cs = mcx;  cs.srcpos = src(s, :);
    [~, detp, ~, seeds] = mcxlab(cs);
    for d = 1:Nd
        sel = detp.detid == d;
        L = detp.ppath(sel, 1);  w = exp(-mua * L);
        Lmcx((s-1)*Nd + d) = sum(w .* L) / sum(w);
        rep = cs;  rep.seed = seeds.data;    % replaydet choisit le détecteur
        rep.outputtype = 'wl';  rep.replaydet = d;
        f = mcxlab(rep);
        wl = sum(f.data, 4);
        Jmcx((s-1)*Nd + d, :, :, :) = -wl / sum(wl(:)) * Lmcx((s-1)*Nd + d);
    end
end
k = (s_ - 1) * Nd + d_;                     % ordre MCX -> ordre de Redbird
Jmcx = Jmcx(k, :, :, :);  Lmcx = Lmcx(k);
disp('<L> MCX et -sum(J)/M Redbird (mm) :');  disp([Lmcx, -somme]);
