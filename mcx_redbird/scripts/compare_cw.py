"""Comparer MCX et Redbird en régime continu (CW), sur une même grille.

    python3 compare_cw.py

Étapes :

1. un maillage tétraédrique construit sur la grille de voxels de MCX
   (``grille_tetra``) : nœuds = coins des voxels, même repère ;
2. Redbird (diffusion, éléments finis) : fluence aux nœuds, convertie en
   moyenne par voxel, et réflectance de surface R = phi(z=0) / (2A) ;
3. MCX (Monte Carlo, GPU) : fluence volumique intégrée sur les portes
   temporelles, et réflectance des photons détectés (``pmcx.cwdref``) ;
4. rapports MCX / Redbird le long de la surface, à distance de la source.

La partie Redbird et la solution analytique tournent sur CPU. La partie MCX
demande un GPU : elle est sautée (avec un message) si ``pmcx`` ne peut pas
s'exécuter. Elle n'a pas pu être exécutée lors de la rédaction de ces notes.
"""
import numpy as np
import redbirdpy as rb
from redbirdpy import analytical as an
from redbirdpy.utility import getreff

from grille_tetra import grille_tetra, noeuds_vers_voxels

# --- paramètres communs ------------------------------------------------------
NX, NY, NZ = 60, 60, 30          # voxels de 1 mm
MUA, MUSP, G, N_IN = 0.01, 1.0, 0.9, 1.37
MUS = MUSP / (1 - G)             # MCX veut mu_s et g, Redbird mu_s'
C = NX // 2                      # source au centre de la face z = 0
RHO = np.arange(5.0, 26.0, 1.0)  # distances source-détecteur (mm)
REFF = getreff(N_IN, 1.0)
A = (1 + REFF) / (1 - REFF)
LTR = 1.0 / (MUA + MUSP)

# --- 1. Redbird -------------------------------------------------------------
node, elem, seg = grille_tetra(NX, NY, NZ)
cfg = {"node": node, "elem": elem, "seg": seg,
       # ligne 0 = extérieur ; colonnes [mua mus' g n] : g est ignoré (diffusion)
       "prop": [[0, 0, 1, 1], [MUA, MUSP, 0, N_IN]],
       "srcpos": [C, C, 0], "srcdir": [0, 0, 1],
       "detpos": [[C + r, C, 0] for r in RHO], "detdir": [0, 0, 1]}
cfg, sd = rb.meshprep(cfg)       # enfonce source et détecteurs de l_tr
det_rb, phi = rb.runforward(cfg)
det_rb = np.ravel(det_rb)
phi = np.ravel(phi[:, 0]) if phi.ndim > 1 else phi

# (a) valeur au détecteur = fluence à z = l_tr : la comparer à l'analytique
#     évalué au même point, pas à z = 0
ana_ltr = an.semi_infinite_cw(MUA, MUSP, N_IN, 1.0, np.zeros(3),
                              np.c_[RHO, 0 * RHO, LTR + 0 * RHO])
# (b) réflectance de surface : R = phi(z = 0) / (2A)
surf = np.isclose(node[:, 1], C) & np.isclose(node[:, 2], 0)
xs = node[surf, 0] - C
R_rb = np.interp(RHO, xs[np.argsort(xs)], phi[surf][np.argsort(xs)]) / (2 * A)
R_kienle = an.semi_infinite_cw_flux(MUA, MUSP, N_IN, 1.0, np.zeros(3),
                                    np.c_[RHO, 0 * RHO, 0 * RHO])
# (c) fluence moyenne par voxel, pour comparer au volume de MCX
phi_vox = noeuds_vers_voxels(phi, NX, NY, NZ)

print(" rho   det_RB/ana(l_tr)   R_RB/Kienle")
for r, a, b in zip(RHO[::5], (det_rb / ana_ltr)[::5], (R_rb / R_kienle)[::5]):
    print(f"{r:4.0f}   {a:8.3f}          {b:8.3f}")

# --- 2. MCX (GPU) -----------------------------------------------------------
TEND = 2e-8                     # 20 ns : assez long pour ne rien tronquer
mcx = {
    "nphoton": int(1e8),
    "vol": np.ones((NX, NY, NZ), dtype=np.uint8),
    "prop": [[0, 0, 1, 1], [MUA, MUS, G, N_IN]],   # mêmes lignes qu'au-dessus
    "srcpos": [C, C, 0], "srcdir": [0, 0, 1],
    "issrcfrom0": 1,            # voxel (i,j,k) = [i,i+1]x[j,j+1]x[k,k+1]
    "tstart": 0, "tend": TEND, "tstep": TEND,      # une seule porte
    "isreflect": 1,             # Fresnel à la surface, comme R_eff de Redbird
    "isnormalized": 1,
    "outputtype": "flux",       # taux de fluence, 1/(mm^2 s), par porte
    "detpos": [[C + r, C, 0, 1.0] for r in RHO],   # disques de rayon 1 mm
    "savedetflag": "dp",
    "unitinmm": 1.0,
    "seed": 1648335518,
}
try:
    import pmcx
    res = pmcx.run(mcx)
except Exception as err:        # pas de GPU, pas de pmcx...
    print("\nMCX non exécuté :", err)
    raise SystemExit

# fluence CW = somme des portes x durée d'une porte (1/mm^2)
phi_mcx = np.asarray(res["flux"]).sum(axis=-1) * mcx["tstep"]
R_mcx = pmcx.cwdref(res["detp"], mcx)

# comparaison volumique sur la première couche (centres à z = 0.5 mm) et
# sur une couche à mi-profondeur, loin de la source
for k in (0, 5):
    v_mc = phi_mcx[C + RHO.astype(int), C, k]
    v_rb = phi_vox[C + RHO.astype(int), C, k]
    print(f"\ncouche k = {k} (z = {k + 0.5} mm), MCX / Redbird :")
    print(np.round(v_mc / v_rb, 3))
print("\nréflectance MCX / Redbird :", np.round(R_mcx / R_rb, 3))
print("réflectance MCX / Kienle  :", np.round(R_mcx / R_kienle, 3))
