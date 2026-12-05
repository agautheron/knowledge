"""Comparer MCX et Redbird en temps (TPSF) et en fréquence (FD).

    python3 compare_temporel.py

1. Redbird résolu en temps (Crank-Nicolson, ``runtd``) : courbes phi(t) aux
   détecteurs, comparées à la solution semi-infinie au même point (z = l_tr) ;
2. Redbird en domaine fréquentiel (``omega``) et la même grandeur obtenue
   par transformée de Fourier de la TPSF : les deux doivent coïncider ;
3. MCX : fluence par porte temporelle, TPSF et FD des photons détectés.

La partie MCX demande un GPU ; elle est sautée si ``pmcx`` ne peut pas
s'exécuter. Elle n'a pas pu être exécutée lors de la rédaction de ces notes.
"""
import numpy as np
import redbirdpy as rb
from redbirdpy import analytical as an

from grille_tetra import grille_tetra

NX, NY, NZ = 50, 50, 25
MUA, MUSP, G, N_IN = 0.01, 1.0, 0.9, 1.37
C = NX // 2
RHO = np.array([10.0, 15.0, 20.0])
LTR = 1.0 / (MUA + MUSP)
F_MOD = 100e6                         # Hz
T0, DT, T1 = 0.0, 20e-12, 5e-9        # grille temporelle Redbird (s)

node, elem, seg = grille_tetra(NX, NY, NZ)
base = {"node": node, "elem": elem, "seg": seg,
        "prop": [[0, 0, 1, 1], [MUA, MUSP, 0, N_IN]],
        "srcpos": [C, C, 0], "srcdir": [0, 0, 1],
        "detpos": [[C + r, C, 0] for r in RHO], "detdir": [0, 0, 1]}

# --- 1. Redbird en temps ------------------------------------------------------
cfg = dict(base, tstart=T0, tstep=DT, tend=T1)
cfg, sd = rb.meshprep(cfg)
tpsf_rb, _ = rb.runforward(cfg)       # Ndet x Nsrc x Nt, 1/(mm^2 s)
tpsf_rb = np.asarray(tpsf_rb)[:, 0, :]
t = np.arange(T0, T1 + 0.5 * DT, DT)
ana = an.semi_infinite_td(MUA, MUSP, N_IN, 1.0, np.zeros(3),
                          np.c_[RHO, 0 * RHO, LTR + 0 * RHO], t[1:]).T
print("pic Redbird / pic analytique :",
      np.round(tpsf_rb[:, 1:].max(1) / ana.max(1), 3))
print("instant du pic (ns), Redbird :", t[tpsf_rb.argmax(1)] * 1e9,
      " analytique :", t[1:][ana.argmax(1)] * 1e9)

# --- 2. FD : direct, et par transformée de Fourier de la TPSF -------------------
w = 2 * np.pi * F_MOD
cfg_fd = dict(base, omega=w)
cfg_fd, _ = rb.meshprep(cfg_fd)
fd_rb, _ = rb.runforward(cfg_fd)
fd_rb = np.ravel(fd_rb)
# TF discrète (règle des trapèzes) ; convention exp(-i w t) => phase = -angle
fd_tf = np.trapezoid(tpsf_rb * np.exp(-1j * w * t), t, axis=1)
cw = np.trapezoid(tpsf_rb, t, axis=1)
print("|FD direct| / |TF(TPSF)| :", np.round(np.abs(fd_rb) / np.abs(fd_tf), 3))
print("phase (deg), direct :", np.round(np.degrees(-np.angle(fd_rb)), 2),
      " TF :", np.round(np.degrees(-np.angle(fd_tf)), 2))
print("fraction du CW au-delà de tend (lecture de la queue) :",
      np.array2string(tpsf_rb[:, -1] * DT / cw, precision=1))

# --- 3. MCX ------------------------------------------------------------------
mcx = {
    "nphoton": int(1e8),
    "vol": np.ones((NX, NY, NZ), dtype=np.uint8),
    "prop": [[0, 0, 1, 1], [MUA, MUSP / (1 - G), G, N_IN]],
    "srcpos": [C, C, 0], "srcdir": [0, 0, 1], "issrcfrom0": 1,
    # portes de 50 ps jusqu'à 5 ns : MCX arrête les photons à tend, ils sont
    # PERDUS pour la fluence ET pour les détecteurs (voir le chapitre 3)
    "tstart": 0, "tend": 5e-9, "tstep": 5e-11,
    "isreflect": 1, "outputtype": "flux",
    "detpos": [[C + r, C, 0, 1.0] for r in RHO], "savedetflag": "dp",
    "seed": 1648335518,
}
try:
    import pmcx
    res = pmcx.run(mcx)
except Exception as err:
    print("\nMCX non exécuté :", err)
    raise SystemExit

# (a) fluence volumique : porte k centrée en tstart + (k + 1/2) tstep
flux = np.asarray(res["flux"])                 # Nx Ny Nz Nt, 1/(mm^2 s)
tg = mcx["tstart"] + (np.arange(flux.shape[-1]) + 0.5) * mcx["tstep"]
# (b) TPSF des photons détectés : temps de vol = sum(ppath * n) / c0
detp = res["detp"]
c0 = 299792458000.0
for d in range(len(RHO)):
    sel = detp["detid"] == d + 1
    L = detp["ppath"][sel]                     # chemins partiels par milieu (mm)
    wgt = np.exp(-L @ np.array([MUA]))         # poids de Beer-Lambert
    tof = (L @ np.array([N_IN])) / c0
    aire = np.pi * mcx["detpos"][d][3] ** 2
    H, e = np.histogram(tof, np.arange(0, 1e-8, 5e-11), weights=wgt)
    tpsf_mc = H / (aire * mcx["nphoton"] * 5e-11)  # réflectance 1/(mm^2 s)
    fd_mc = np.sum(wgt * np.exp(-1j * w * tof)) / (aire * mcx["nphoton"])
    print(f"rho = {RHO[d]:g} mm : phase MCX = {np.degrees(-np.angle(fd_mc)):.2f} deg,"
          f" Redbird = {np.degrees(-np.angle(fd_rb[d])):.2f} deg")
