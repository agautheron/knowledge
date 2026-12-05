"""Comparer les jacobiens en absorption de MCX et de Redbird.

    python3 compare_jacobien.py

1. Redbird : jacobien nodal J = dM/dmua (une ligne par paire
   source-détecteur), contrôlé par différence finie et par la règle de
   somme  sum_k J_k / M = d ln M / d mua = - <L>  (chemin moyen, mm) ;
2. passage au même objet que MCX : jacobien relatif par voxel ;
3. MCX : jacobien par rejeu des photons détectés (``outputtype`` =
   'jacobian') puis remise dans l'ordre des paires de Redbird.

La partie MCX demande un GPU ; elle est sautée si ``pmcx`` ne peut pas
s'exécuter. Elle n'a pas pu être exécutée lors de la rédaction de ces notes.
"""
import numpy as np
import redbirdpy as rb

from grille_tetra import grille_tetra, noeuds_vers_voxels

NX, NY, NZ = 40, 40, 20
MUA, MUSP, G, N_IN = 0.01, 1.0, 0.9, 1.37
C = NX // 2
SRC = [[C - 5, C, 0], [C - 5, C - 5, 0]]          # Ns = 2
DET = [[C + 5, C, 0], [C + 10, C, 0], [C + 5, C + 5, 0]]  # Nd = 3
NS, ND = len(SRC), len(DET)

node, elem, seg = grille_tetra(NX, NY, NZ)


def forward(mua):
    cfg = {"node": node, "elem": elem, "seg": seg,
           "prop": [[0, 0, 1, 1], [mua, MUSP, 0, N_IN]],
           "srcpos": SRC, "srcdir": [0, 0, 1], "detpos": DET, "detdir": [0, 0, 1]}
    cfg, sd = rb.meshprep(cfg)
    det, phi = rb.runforward(cfg)
    return cfg, sd, np.asarray(det), phi


# --- 1. Redbird ----------------------------------------------------------------
cfg, sd, det, phi = forward(MUA)
J_noeud, _ = rb.jac(sd, phi, cfg["deldotdel"], cfg["elem"], cfg["evol"])
# sd : une ligne par paire, [source, colonne du détecteur dans phi, actif],
# indices à partir de 0 en Python ; les colonnes Ns.. de phi sont les
# détecteurs (solutions adjointes). Ordre des lignes : source la plus rapide.
SD = np.asarray(sd)[:, :2].astype(int)
paires = [(s, dcol - NS) for s, dcol in SD]       # (s, d) à partir de 0
print("paires (s, d) dans l'ordre de Redbird :", paires)
M = np.array([det[d, s] for s, d in paires])      # det : Nd x Ns

somme = J_noeud.sum(axis=1) / M                   # = d ln M / d mua
_, _, det2, _ = forward(MUA * 1.01)
M2 = np.array([det2[d, s] for s, d in paires])
df = (np.log(M2) - np.log(M)) / (0.01 * MUA)
print("sum J / M        :", np.round(somme, 2), "mm")
print("diff. finie      :", np.round(df, 2), "mm")

# --- 2. vers le format MCX : relatif, par voxel, par mm^3 -------------------------
# J_noeud[k] intègre déjà le volume de support du nœud k (mm^3) : on divise
# par nvol pour une densité, puis on moyenne les 8 coins de chaque voxel.
dens = J_noeud / (M[:, None] * cfg["nvol"][None, :])
J_vox = np.stack([noeuds_vers_voxels(d, NX, NY, NZ) for d in dens])  # (paires, Nx, Ny, Nz)
print("sum J_vox * 1 mm^3 :", np.round(J_vox.sum(axis=(1, 2, 3)), 2), "mm")

# --- 3. MCX : rejeu des photons détectés -------------------------------------------
# 'wl' = somme, pour chaque voxel, des poids x chemins partiels des photons
# rejoués. Pour un milieu homogène : d ln M / d mua_j = - wl_j / W, W étant le
# poids total détecté. La normalisation absolue des sorties de rejeu dépend
# de la version et de isnormalized : on impose donc la somme -<L>, calculée
# directement sur les photons détectés, et l'on compare la FORME du jacobien.
mcx = {
    "nphoton": int(1e8),
    "vol": np.ones((NX, NY, NZ), dtype=np.uint8),
    "prop": [[0, 0, 1, 1], [MUA, MUSP / (1 - G), G, N_IN]],
    "srcdir": [0, 0, 1], "issrcfrom0": 1,
    "tstart": 0, "tend": 1e-8, "tstep": 1e-8, "isreflect": 1,
    "detpos": [d + [1.0] for d in DET], "savedetflag": "dp",
    "issaveseed": 1,
}
try:
    import pmcx
    J_mcx = np.zeros((NS * ND, NX, NY, NZ))
    L_mcx = np.zeros(NS * ND)
    for s in range(NS):                          # une simulation par source
        cfg_s = dict(mcx, srcpos=SRC[s], seed=1648335518 + s)
        res = pmcx.run(cfg_s)
        detp = res["detp"]
        for d in range(ND):
            sel = np.ravel(detp["detid"]) == d + 1
            L = np.ravel(detp["ppath"][sel])     # un seul milieu
            w = np.exp(-MUA * L)
            L_mcx[s * ND + d] = np.sum(w * L) / np.sum(w)   # <L> pondéré
            # tous les germes ; replaydet ne rejoue que ceux du détecteur d
            rep = dict(cfg_s, seed=res["seeds"], outputtype="wl", replaydet=d + 1)
            wl = np.asarray(pmcx.run(rep)["flux"]).sum(axis=-1)
            J_mcx[s * ND + d] = -wl / wl.sum() * L_mcx[s * ND + d]  # ordre MCX
except Exception as err:
    print("\nMCX non exécuté :", err)
    raise SystemExit

# remettre dans l'ordre des lignes de Redbird (donné par sd)
ordre = [s * ND + d for s, d in paires]
J_mcx, L_mcx = J_mcx[ordre], L_mcx[ordre]
print("<L> MCX     :", np.round(L_mcx, 2), "mm")
print("-sum J/M RB :", np.round(-somme, 2), "mm")
# forme : corrélation voxel à voxel, hors des voxels de la source et du détecteur
for p in range(len(paires)):
    a, b = J_mcx[p].ravel(), J_vox[p].ravel()
    m = (a < 0) & (b < 0)
    print(f"paire {paires[p]} : corrélation des log = "
          f"{np.corrcoef(np.log(-a[m]), np.log(-b[m]))[0, 1]:.3f}")
