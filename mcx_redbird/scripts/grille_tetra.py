"""Maillage tétraédrique construit sur la grille de voxels de MCX.

Chaque voxel est coupé en 6 tétraèdres (découpage de Kuhn, conforme d'un
voxel à l'autre). Les nœuds sont les coins des voxels : avec
issrcfrom0 = 1 dans MCX, le voxel (i, j, k) (indices à partir de 0)
occupe [i, i+1] x [j, j+1] x [k, k+1] en unités de voxel, et le nœud
(i, j, k) du maillage est au point (i, j, k) * unitinmm. Les deux codes
partagent alors exactement le même repère.
"""
import numpy as np


def grille_tetra(nx, ny, nz, h=1.0, labels=None):
    """Maillage de la boîte [0, nx*h] x [0, ny*h] x [0, nz*h].

    Renvoie node (N, 3) en mm, elem (M, 4) en indices 1-based (convention
    Redbird et iso2mesh) et seg (M,), l'étiquette du voxel parent de chaque
    tétraèdre (1 partout si labels n'est pas donné, sinon labels[i, j, k]).
    """
    x, y, z = np.meshgrid(np.arange(nx + 1), np.arange(ny + 1),
                          np.arange(nz + 1), indexing="ij")
    node = np.c_[x.ravel(), y.ravel(), z.ravel()] * float(h)

    def idx(i, j, k):
        return (i * (ny + 1) + j) * (nz + 1) + k

    i, j, k = [a.ravel() for a in np.meshgrid(np.arange(nx), np.arange(ny),
                                              np.arange(nz), indexing="ij")]
    coins = [idx(i + a, j + b, k + c) for a, b, c in
             [(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0),
              (0, 0, 1), (1, 0, 1), (0, 1, 1), (1, 1, 1)]]
    # les 6 chemins du coin 0 au coin 7 le long des arêtes du cube
    chemins = [(1, 3), (1, 5), (2, 3), (2, 6), (4, 5), (4, 6)]
    elem = np.concatenate([np.c_[coins[0], coins[a], coins[b], coins[7]]
                           for a, b in chemins]) + 1
    if labels is None:
        seg = np.ones(elem.shape[0], dtype=int)
    else:
        seg = np.tile(np.asarray(labels).ravel(), len(chemins)).astype(int)
    return node, elem, seg


def noeuds_vers_voxels(phi_noeud, nx, ny, nz):
    """Valeur au centre de chaque voxel : moyenne des 8 nœuds du coin.

    C'est la valeur à comparer à la sortie de MCX (moyenne sur le voxel).
    """
    p = np.asarray(phi_noeud).reshape(nx + 1, ny + 1, nz + 1, -1)
    v = sum(p[a:a + nx, b:b + ny, c:c + nz]
            for a in (0, 1) for b in (0, 1) for c in (0, 1)) / 8.0
    return v.squeeze()
