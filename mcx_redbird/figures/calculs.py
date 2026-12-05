"""Calculs des figures : Redbird (diffusion, éléments finis) et Monte Carlo CPU.

Ce script n'est PAS exécuté par le Makefile : il demande redbirdpy et numba
et dure une dizaine de minutes. Il écrit donnees.json, que lit figures.py.

    python3 mcx_redbird/figures/calculs.py

Le Monte Carlo utilisé ici (mc_cpu.py) est une référence CPU simplifiée,
écrite pour ces notes : milieu semi-infini, diffusion isotrope. Ce n'est
pas MCX (aucun GPU n'était disponible pour préparer ces figures).
"""
import gc
import json
import os
import sys
import time

import numpy as np
import redbirdpy as rb
from redbirdpy import analytical as an
from redbirdpy.utility import getreff

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
sys.path.insert(0, os.path.join(ICI, "..", "scripts"))
from grille_tetra import grille_tetra  # noqa: E402
from mc_cpu import simule  # noqa: E402

MUA, MUSP, N_IN = 0.01, 1.0, 1.37
C0 = 299792458000.0  # mm/s
REFF = getreff(N_IN, 1.0)
A_BC = (1 + REFF) / (1 - REFF)
OUT = {"mua": MUA, "musp": MUSP, "n": N_IN, "reff": REFF}


def redbird(nx, ny, nz, src, dets, mua=MUA, omega=0.0):
    node, elem, seg = grille_tetra(nx, ny, nz)
    cfg = {"node": node, "elem": elem, "seg": seg,
           "prop": [[0, 0, 1, 1], [mua, MUSP, 0, N_IN]],
           "srcpos": src, "srcdir": [0, 0, 1],
           "detpos": dets, "detdir": [0, 0, 1], "omega": omega}
    cfg, sd = rb.meshprep(cfg)
    det, phi = rb.runforward(cfg)
    return cfg, sd, np.ravel(det), phi


def ligne(node, phi, **fixe):
    """Valeurs nodales le long d'une ligne (deux coordonnées fixées)."""
    m = np.ones(len(node), bool)
    libre = [k for k in "xyz" if k not in fixe][0]
    for k, v in fixe.items():
        m &= np.isclose(node[:, "xyz".index(k)], v)
    c = node[m, "xyz".index(libre)]
    o = np.argsort(c)
    return c[o], phi[m][o]


t0 = time.time()

# --- 1. CW : même point de comparaison, taille du domaine ---------------------
rho_det = np.arange(5.0, 21.0, 1.0)
for nom, (nx, nz) in {"petit": (50, 25), "grand": (70, 35)}.items():
    c = nx // 2
    dets = [[c + r, c, 0] for r in rho_det]
    cfg, sd, det, phi = redbird(nx, nx, nz, [c, c, 0], dets)
    x, ps = ligne(cfg["node"], phi[:, 0], y=c, z=0)
    _, p1 = ligne(cfg["node"], phi[:, 0], y=c, z=1)
    zz, pa = ligne(cfg["node"], phi[:, 0], x=c, y=c)
    OUT["cw_" + nom] = {"rho_det": rho_det.tolist(), "det": det.tolist(),
                        "x": (x - c).tolist(), "phi_z0": ps.tolist(),
                        "phi_z1": p1.tolist(), "z_axe": zz.tolist(),
                        "phi_axe": pa.tolist()}
    print(nom, "fait", time.time() - t0, flush=True)
    if nom == "petit":
        # jacobien du détecteur à 15 mm (5 détecteurs : on prend celui de 15 mm)
        idet = int(np.where(rho_det == 15)[0][0])
        Jn, _ = rb.jac(sd, phi, cfg["deldotdel"], cfg["elem"], cfg["evol"])
        Jd = np.ravel(Jn[idet])
        M = det[idet]
        node = cfg["node"]
        m = np.isclose(node[:, 1], c)
        OUT["jac_rb"] = {"x": (node[m, 0] - c).tolist(), "z": node[m, 2].tolist(),
                         "dens": (Jd[m] / (M * cfg["nvol"][m])).tolist(),
                         "somme": float(Jd.sum() / M)}
        # différence finie sur mua (milieu homogène)
        _, _, det2, _ = redbird(nx, nx, nz, [c, c, 0], dets, mua=MUA * 1.01)
        OUT["jac_rb"]["diff_finie"] = float(
            (np.log(det2[idet]) - np.log(M)) / (0.01 * MUA))
        print("jacobien fait", time.time() - t0, flush=True)
        del Jn, Jd
    del cfg, sd, phi
    gc.collect()

# --- 2. FD 100 MHz -------------------------------------------------------------
f_mod = 100e6
c = 25
cfg, sd, det, phi = redbird(50, 50, 25, [c, c, 0], [[c + r, c, 0] for r in rho_det],
                            omega=2 * np.pi * f_mod)
OUT["fd_rb"] = {"f": f_mod, "rho": rho_det.tolist(),
                "amp": np.abs(det).tolist(), "phase": (-np.angle(det)).tolist()}
print("FD fait", time.time() - t0)

# --- 3. Monte Carlo CPU --------------------------------------------------------
N = 4_000_000
rho, L, flu, jac, jw = simule(N, MUSP, N_IN, 3000.0, MUA, 0.5, 0.5, 60, 60,
                              15.0, 2.0, -5.0, 0.5, 50, 0.5, 30, MUA, 2024)
print("MC fait", time.time() - t0, len(rho) / N)
OUT["mc"] = {"N": N, "fraction_sortie": len(rho) / N}

edges = np.arange(0.0, 31.0, 1.0)
rc = 0.5 * (edges[1:] + edges[:-1])
aire = np.pi * (edges[1:] ** 2 - edges[:-1] ** 2)
R = {}
for mua in (0.005, 0.01, 0.02):
    w = np.exp(-mua * L)
    H, _ = np.histogram(rho, edges, weights=w)
    H2, _ = np.histogram(rho, edges, weights=w ** 2)
    R[str(mua)] = {"R": (H / aire / N).tolist(),
                   "err": (np.sqrt(H2) / aire / N).tolist(),
                   "kienle": an.semi_infinite_cw_flux(
                       mua, MUSP, N_IN, 1, np.zeros(3), np.c_[rc, 0 * rc, 0 * rc]).tolist()}
OUT["mc"]["rho"] = rc.tolist()
OUT["mc"]["R"] = R

# fluence (mua = 0.01) en (rho, z), cellules de 0.5 mm
dr = dz = 0.5
re = np.arange(61) * dr
vol = np.pi * (re[1:] ** 2 - re[:-1] ** 2)[:, None] * dz
OUT["mc"]["flu_axe"] = (flu[0] / vol[0] / N).tolist()      # rho < 0.5 mm
OUT["mc"]["flu_z"] = ((np.arange(60) + 0.5) * dz).tolist()
OUT["mc"]["flu_surf"] = (flu[:, 1] / vol[:, 0] / N).tolist()  # 0.5 < z < 1 mm
OUT["mc"]["flu_rho"] = (0.5 * (re[1:] + re[:-1])).tolist()

# temps de vol et FD
v = C0 / N_IN
t = L / v
tb = np.arange(0, 6.01e-9, 50e-12)
tpsf = {}
for r0 in (10.0, 20.0):
    sel = np.abs(rho - r0) < 0.5
    for mua in (0.01,):
        H, _ = np.histogram(t[sel], tb, weights=np.exp(-mua * L[sel]))
        tpsf[str(r0)] = (H / (np.pi * ((r0 + .5) ** 2 - (r0 - .5) ** 2)) / N
                         / np.diff(tb)).tolist()
OUT["mc"]["tb"] = (0.5 * (tb[1:] + tb[:-1])).tolist()
OUT["mc"]["tpsf"] = tpsf
# fraction du signal CW manquant si l'on coupe à t > T
T = np.linspace(0.5e-9, 10e-9, 40)
OUT["mc"]["coupure_T"] = T.tolist()
coup = {}
for mua in (0.002, 0.005, 0.01):
    sel = np.abs(rho - 20.0) < 0.5
    w = np.exp(-mua * L[sel])
    coup[str(mua)] = [float(w[t[sel] > Ti].sum() / w.sum()) for Ti in T]
OUT["mc"]["coupure"] = coup
# FD par transformée de Fourier des temps de vol
amp, ph = [], []
for r0 in rho_det:
    sel = np.abs(rho - r0) < 0.5
    z_ = np.sum(np.exp(-MUA * L[sel]) * np.exp(-1j * 2 * np.pi * f_mod * t[sel]))
    a = np.pi * ((r0 + .5) ** 2 - (r0 - .5) ** 2) * N
    amp.append(float(abs(z_) / a))
    ph.append(float(-np.angle(z_)))
OUT["mc"]["fd"] = {"rho": rho_det.tolist(), "amp": amp, "phase": ph}

# sensibilité : densité relative dlnM/dmua par mm^3, plan y = 0
OUT["mc"]["jac"] = {"x0": -5.0, "dx": 0.5, "dz": 0.5,
                    "dens": (-jac / (jw * 0.5 * 0.5 * 0.5)).tolist()}
sel = np.abs(rho - 15.0) < 1.0
w = np.exp(-MUA * L[sel])
OUT["mc"]["chemin_moyen_15"] = float(np.sum(w * L[sel]) / np.sum(w))

with open(os.path.join(ICI, "donnees.json"), "w") as f:
    json.dump(OUT, f, separators=(",", ":"))
print("écrit donnees.json", time.time() - t0)
