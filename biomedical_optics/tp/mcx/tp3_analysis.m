% TP3 : analyse des résultats MCX Cloud (fichiers .jnii) sous MATLAB.
% Nécessite JSONLab (https://neurojson.org/download/jsonlab), qui fournit
% loadjd, et ZMat pour la décompression.

%% Lecture d'un volume MCX : tableau (Nx, Ny, Nz, Nt, Nsrc) -> (Nx, Ny, Nz)
loadvol = @(f) squeeze(sum(getfield(loadjd(f), 'NIFTIData'), 4));

%% Partie 1 : milieu homogène, ajustement de mu_eff
voxel = 0.5;                                    % mm
phi = loadvol('tp3_homogeneous.jnii');
[nx, ny, nz] = size(phi);
cx = nx/2-9:nx/2+10;  cy = ny/2-9:ny/2+10;
profile = squeeze(mean(mean(phi(cx, cy, :), 1), 2));
z = ((1:nz)' - 0.5) * voxel;
fit = z > 10 & z < 40;
p = polyfit(z(fit), log(profile(fit)), 1);
fprintf('mu_eff mesuré : %.4f mm^-1, profondeur : %.2f mm\n', -p(1), -1/p(1));
figure; semilogy(z, profile, z(fit), exp(polyval(p, z(fit))), '--');
xlabel('Depth z (mm)'); ylabel('Fluence (a.u.)'); legend('MCX', 'fit');

%% Partie 2 : vaisseau dans la peau
voxel = 0.005;                                  % mm
vol = loadvol('tp3_skinvessel_532nm.jnii');
[nx, ny, nz] = size(vol);
cut = squeeze(vol(nx/2, :, :))';                % axes (z, y)
figure; subplot(1, 2, 1);
imagesc([0 ny] * voxel, [0 nz] * voxel, log10(cut + min(cut(cut > 0))));
axis image; colorbar; xlabel('y (mm)'); ylabel('z (mm)');
subplot(1, 2, 2);
semilogy(((1:nz) - 0.5) * voxel, squeeze(vol(nx/2, ny/2, :)));
xlabel('z (mm)'); ylabel('Output on the axis (a.u.)');

%% Partie 3 : contraste d'une inclusion
voxel = 0.5;  source_x = 40.5;
ref = loadvol('tp3_reference.jnii');
inc = loadvol('tp3_inclusion.jnii');
[nx, ny, ~] = size(ref);
rho = ((1:nx)' - 0.5 - source_x) * voxel;
keep = rho > 5 & rho < 38;
sref = ref(:, ny/2, 1);  sinc = inc(:, ny/2, 1);
contrast = 1 - sinc(keep) ./ sref(keep);
[cmax, imax] = max(contrast);
rk = rho(keep);
fprintf('contraste maximal : %.1f %% à rho = %.1f mm\n', 100*cmax, rk(imax));
figure; plot(rk, 100 * contrast);
xlabel('Source-detector distance (mm)'); ylabel('Contrast (%)');
