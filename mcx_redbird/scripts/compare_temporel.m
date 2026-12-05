% COMPARE_TEMPOREL  MCX et Redbird en temps (TPSF) et en fréquence (FD).
%
% Mêmes étapes que compare_temporel.py :
%   1. Redbird résolu en temps (cfg.tstart/tstep/tend => rbruntd) ;
%   2. Redbird en FD (cfg.omega), et TF de la TPSF : les deux coïncident ;
%   3. MCX : fluence par porte, TPSF et FD des photons détectés.
% La partie MCX n'a pas pu être exécutée lors de la rédaction de ces notes.

nx = 50; ny = 50; nz = 25;
mua = 0.01; musp = 1; g = 0.9; nin = 1.37;
c = nx / 2;
rho = [10; 15; 20];
fmod = 100e6;  w = 2 * pi * fmod;
t0 = 0; dt = 20e-12; t1 = 5e-9;

[node, elem, seg] = grille_tetra(nx, ny, nz, 1);
base = struct('node', node, 'elem', elem, 'seg', seg, ...
    'prop', [0 0 1 1; mua musp 0 nin], 'srcpos', [c c 0], 'srcdir', [0 0 1], ...
    'detpos', [c + rho, c + 0*rho, 0*rho], 'detdir', [0 0 1]);

% --- 1. Redbird en temps ----------------------------------------------------
cfg = base;  cfg.tstart = t0;  cfg.tstep = dt;  cfg.tend = t1;
cfg = rbmeshprep(cfg);
tpsf_rb = rbrunforward(cfg);            % Ndet x Nsrc x Nt, 1/(mm^2 s)
tpsf_rb = reshape(tpsf_rb(:, 1, :), numel(rho), []);
t = t0:dt:t1;

% --- 2. FD direct et TF de la TPSF (convention exp(-i w t)) ------------------
cfg = base;  cfg.omega = w;
cfg = rbmeshprep(cfg);
fd_rb = rbrunforward(cfg);
fd_tf = trapz(t, tpsf_rb .* exp(-1i * w * t), 2);
cw = trapz(t, tpsf_rb, 2);
disp('|FD direct| / |TF(TPSF)| :');  disp((abs(fd_rb(:)) ./ abs(fd_tf))');
disp('phases (deg), direct puis TF :');
disp([-angle(fd_rb(:)), -angle(fd_tf)]' * 180 / pi);
disp('fraction de queue au-delà de tend :');  disp((tpsf_rb(:, end) * dt ./ cw)');

% --- 3. MCX -----------------------------------------------------------------
if ~exist('mcxlab', 'file')
    disp('mcxlab absent : partie MCX sautée'); return;
end
clear mcx
mcx.nphoton = 1e8;
mcx.vol = uint8(ones(nx, ny, nz));
mcx.prop = [0 0 1 1; mua musp/(1-g) g nin];
mcx.srcpos = [c c 0];  mcx.srcdir = [0 0 1];  mcx.issrcfrom0 = 1;
mcx.tstart = 0;  mcx.tend = 5e-9;  mcx.tstep = 5e-11;  % portes de 50 ps
mcx.isreflect = 1;  mcx.outputtype = 'flux';
mcx.detpos = [c + rho, c + 0*rho, 0*rho, ones(size(rho))];
mcx.savedetflag = 'dp';  mcx.gpuid = 1;  mcx.autopilot = 1;

[flux, detp] = mcxlab(mcx);
tg = mcx.tstart + ((1:size(flux.data, 4)) - 0.5) * mcx.tstep;   % centres des portes
c0 = 299792458000;                                             % mm/s
for d = 1:numel(rho)
    sel = detp.detid == d;
    L = detp.ppath(sel, :);                % chemins partiels (mm)
    wgt = exp(-L * mua);
    tof = L * nin / c0;
    aire = pi * mcx.detpos(d, 4)^2;
    fd_mc = sum(wgt .* exp(-1i * w * tof)) / (aire * mcx.nphoton);
    fprintf('rho = %g mm : phase MCX = %.2f deg, Redbird = %.2f deg\n', ...
        rho(d), -angle(fd_mc) * 180 / pi, -angle(fd_rb(d)) * 180 / pi);
end
