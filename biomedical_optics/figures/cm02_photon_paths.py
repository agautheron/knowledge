"""Figure du CM2 : trajets des photons détectés en réflectance diffuse.

Monte Carlo minimal (diffusion isotrope, milieu semi-infini, indices
adaptés). Les photons partent de l'origine vers +z ; on garde ceux qui
ressortent à une distance rho de la source comprise entre 9 et 11 mm.
La simulation est faite deux fois avec la même graine : la première
passe repère les photons détectés, la seconde enregistre leurs trajets.
"""
import os
import numpy as np
import matplotlib.pyplot as plt
import style  # noqa: F401

here = os.path.dirname(os.path.abspath(__file__))

MU_S = 1.0          # mm^-1, diffusion isotrope : mu_s' = mu_s
MU_A = 0.01         # mm^-1
RHO_DET = (9.0, 11.0)
N = 200_000
MAX_STEPS = 3000
R_MAX = 60.0        # mm, photons perdus au-delà


def simulate(record=None, phi_rec=None, w_rec=None, keep=()):
    """Renvoie (détecté, longueur de trajet, azimut de sortie).

    Si `record` (masque des photons à suivre) est fourni, avec leur azimut
    de sortie `phi_rec` et leur poids `w_rec`, renvoie la carte de densité
    des trajets (pondérée par l'absorption) et quelques trajets individuels.
    """
    rng = np.random.default_rng(12)
    pos = np.zeros((N, 3))
    dirn = np.tile([0.0, 0.0, 1.0], (N, 1))
    length = np.zeros(N)
    alive = np.ones(N, bool)
    detected = np.zeros(N, bool)
    phi_out = np.zeros(N)
    if record is not None:
        edges_x = np.linspace(-4, 14, 181)
        edges_z = np.linspace(0, 10, 101)
        density = np.zeros((180, 100))
        tracks = {int(k): [np.zeros(3)] for k in keep}
    for _ in range(MAX_STEPS):
        idx = np.flatnonzero(alive)
        if idx.size == 0:
            break
        s = -np.log(rng.random(idx.size)) / MU_S
        new = pos[idx] + s[:, None] * dirn[idx]
        # sortie par la surface z = 0
        out = new[:, 2] < 0
        frac = np.where(out, pos[idx, 2] / np.maximum(pos[idx, 2] - new[:, 2], 1e-12), 1.0)
        new = pos[idx] + (frac * s)[:, None] * dirn[idx]
        length[idx] += frac * s
        if record is not None:
            sel = record[idx]
            if sel.any():
                # points le long des segments, tournés vers l'azimut de sortie
                a, b = pos[idx][sel], new[sel]
                ph = phi_rec[idx][sel]
                w = w_rec[idx][sel]
                for t in np.linspace(0, 1, 6)[1:]:
                    p = a + t * (b - a)
                    xr = p[:, 0] * np.cos(ph) + p[:, 1] * np.sin(ph)
                    h, _, _ = np.histogram2d(xr, p[:, 2], [edges_x, edges_z], weights=w)
                    density += h
                for k in np.intersect1d(idx[sel], keep):
                    j = np.searchsorted(idx, k)
                    tracks[int(k)].append(new[j].copy())
        pos[idx] = new
        ex = idx[out]
        rho = np.hypot(pos[ex, 0], pos[ex, 1])
        detected[ex] = (rho >= RHO_DET[0]) & (rho <= RHO_DET[1])
        phi_out[ex] = np.arctan2(pos[ex, 1], pos[ex, 0])
        alive[ex] = False
        alive[idx[np.linalg.norm(new, axis=1) > R_MAX]] = False
        # nouvelle direction isotrope pour les photons restants
        sc = idx[~out]
        cost = 2 * rng.random(sc.size) - 1
        psi = 2 * np.pi * rng.random(sc.size)
        sint = np.sqrt(1 - cost**2)
        dirn[sc] = np.column_stack([sint * np.cos(psi), sint * np.sin(psi), cost])
    if record is None:
        return detected, length, phi_out
    return density, edges_x, edges_z, tracks


detected, length, phi_out = simulate()
w_all = np.exp(-MU_A * length)
weight = w_all[detected]
dpf = np.sum(weight * length[detected]) / np.sum(weight) / 10.0
# deux trajets individuels de longueur proche du premier quartile
det_idx = np.flatnonzero(detected)
q1 = np.quantile(length[det_idx], 0.25)
keep = det_idx[np.argsort(np.abs(length[det_idx] - q1))[:2]]
density, ex, ez, tracks = simulate(record=detected, phi_rec=phi_out, w_rec=w_all,
                                   keep=keep)

fig, ax = plt.subplots(figsize=(4.6, 2.8), layout="constrained")
ax.add_patch(plt.Rectangle((-4, 0), 18, 10, color="#f6d8cf", lw=0, zorder=0))
im = ax.pcolormesh(ex, ez, np.log10(density.T + 1), cmap="magma_r", alpha=0.85)
for k, tr in tracks.items():
    tr = np.array(tr)
    xr = tr[:, 0] * np.cos(phi_out[k]) + tr[:, 1] * np.sin(phi_out[k])
    ax.plot(xr, tr[:, 2], lw=0.6, color="tab:blue")
ax.plot([0], [0], marker="v", ms=7, color="tab:red", clip_on=False)
ax.plot([10], [0], marker="s", ms=6, color="0.2", clip_on=False)
ax.text(0, -0.6, "source", ha="center", fontsize=6)
ax.text(10, -0.6, "detector", ha="center", fontsize=6)
ax.set_xlim(-4, 14)
ax.set_ylim(10, -1)
ax.set_xlabel("Distance along the source-detector axis (mm)")
ax.set_ylabel("Depth (mm)")
ax.set_title(f"Detected photons, d = 10 mm, $\\mu_s'$ = {MU_S:g} mm$^{{-1}}$, "
             f"$\\mu_a$ = {MU_A:g} mm$^{{-1}}$ (DPF ≈ {dpf:.1f})")
cb = fig.colorbar(im, ax=ax, shrink=0.8)
cb.set_label("log$_{10}$ path density")
fig.savefig(os.path.join(here, "cm02_photon_paths.png"))
print(f"detected: {detected.sum()}, DPF = {dpf:.2f}")
