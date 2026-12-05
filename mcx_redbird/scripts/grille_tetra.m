function [node, elem, seg] = grille_tetra(nx, ny, nz, h, labels)
% GRILLE_TETRA  Maillage tétraédrique construit sur la grille de voxels de MCX.
%
%   [node, elem, seg] = grille_tetra(nx, ny, nz, h, labels)
%
%   Chaque voxel est coupé en 6 tétraèdres (découpage de Kuhn, conforme
%   d'un voxel à l'autre). Les nœuds sont les coins des voxels : avec
%   cfg.issrcfrom0 = 1 dans MCX, le voxel (i, j, k) (indices à partir de 0)
%   occupe [i, i+1] x [j, j+1] x [k, k+1] en unités de voxel, et le nœud
%   (i, j, k) est au point (i, j, k) * h. Les deux codes partagent alors
%   exactement le même repère.
%
%   node : (N, 3) en mm ; elem : (M, 4), indices à partir de 1 ;
%   seg : (M, 1), étiquette du voxel parent (labels(i,j,k), 1 par défaut).

if nargin < 4, h = 1; end
[x, y, z] = ndgrid(0:nx, 0:ny, 0:nz);
% ordre des nœuds : z le plus rapide, puis y, puis x (comme la version Python)
node = [reshape(permute(x, [3 2 1]), [], 1), ...
        reshape(permute(y, [3 2 1]), [], 1), ...
        reshape(permute(z, [3 2 1]), [], 1)] * h;
idx = @(i, j, k) (i * (ny + 1) + j) * (nz + 1) + k;
[i, j, k] = ndgrid(0:nx-1, 0:ny-1, 0:nz-1);
i = reshape(permute(i, [3 2 1]), [], 1);
j = reshape(permute(j, [3 2 1]), [], 1);
k = reshape(permute(k, [3 2 1]), [], 1);
d = [0 0 0; 1 0 0; 0 1 0; 1 1 0; 0 0 1; 1 0 1; 0 1 1; 1 1 1];
coins = zeros(numel(i), 8);
for c = 1:8
    coins(:, c) = idx(i + d(c, 1), j + d(c, 2), k + d(c, 3));
end
% les 6 chemins du coin 1 au coin 8 le long des arêtes du cube
chemins = [2 4; 2 6; 3 4; 3 7; 5 6; 5 7];
elem = zeros(6 * numel(i), 4);
for p = 1:6
    elem((p-1)*numel(i) + (1:numel(i)), :) = ...
        [coins(:, 1), coins(:, chemins(p, 1)), coins(:, chemins(p, 2)), coins(:, 8)];
end
elem = elem + 1;
if nargin < 5 || isempty(labels)
    seg = ones(size(elem, 1), 1);
else
    lab = reshape(permute(labels, [3 2 1]), [], 1);
    seg = repmat(lab, 6, 1);
end
end
