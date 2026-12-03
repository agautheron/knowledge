"""Figures Monte Carlo des CM4 et CM5 (voir mc.py).

Milieu semi-infini, indice adapté : mu_a = 0.01 mm^-1, mu_s = 10 mm^-1,
g = 0.9 (mu_s' = 1 mm^-1).
"""
import os
import numpy as np
import matplotlib.pyplot as plt
import style  # noqa: F401
from mc import simulate, farrell_R, diffusion_params

here = os.path.dirname(os.path.abspath(__file__))

MUA, MUS, G = 0.01, 10.0, 0.9
MUSP = MUS * (1 - G)
N = 100_000

rho_edges = np.concatenate([np.linspace(0, 2, 41), np.linspace(2.25, 12, 40)])
r_edges = np.linspace(0, 8, 81)
z_edges = np.linspace(0, 8, 81)
res = simulate(N, MUA, MUS, G, rho_edges, r_edges, z_edges, seed=1)
rho_c = 0.5 * (rho_edges[1:] + rho_edges[:-1])

# CM4 : diffusion contre Monte Carlo -------------------------------------------
R_da = farrell_R(rho_c, MUA, MUSP)
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(3.6, 3.6), sharex=True,
                               gridspec_kw={"height_ratios": [2, 1]}, layout="constrained")
ax1.semilogy(rho_c, res["R_rho"], "o", ms=2, color="0.2", label=f"Monte Carlo ($10^{{{np.log10(N):.0f}}}$ photons)")
rr = np.linspace(0.05, 12, 400)
ax1.semilogy(rr, farrell_R(rr, MUA, MUSP), color="tab:red", label="diffusion (Farrell)")
ax1.set_ylabel("$R(\\rho)$ (mm$^{-2}$)")
ax1.legend()
ax1.set_title(f"$\\mu_a$ = {MUA:g}, $\\mu_s$ = {MUS:g} mm$^{{-1}}$, g = {G}, matched index")
ax2.plot(rho_c, R_da / res["R_rho"], color="tab:red")
ax2.axhline(1, color="0.5", lw=0.5)
ax2.axvspan(0, 1 / (MUA + MUSP), color="0.9", lw=0)
ax2.text(0.1, 1.35, "$\\rho < \\ell^*$", fontsize=6)
ax2.set_ylim(0.4, 1.6)
ax2.set_xlim(0, 12)
ax2.set_xlabel("Source-detector distance $\\rho$ (mm)")
ax2.set_ylabel("DA / MC")
fig.savefig(os.path.join(here, "cm04_da_vs_mc.png"))

# CM5 : carte de fluence -------------------------------------------------------
phi = res["A_rz"] / MUA                       # fluence (mm^-2 par W incident)
img = np.concatenate([phi[::-1], phi], axis=0).T
x_edges = np.concatenate([-r_edges[::-1], r_edges[1:]])
fig, ax = plt.subplots(figsize=(3.8, 2.9), layout="constrained")
im = ax.pcolormesh(x_edges, z_edges, np.log10(np.maximum(img, 1e-6)), cmap="inferno",
                   vmin=-4, vmax=1)
xc = 0.5 * (x_edges[1:] + x_edges[:-1])
zc = 0.5 * (z_edges[1:] + z_edges[:-1])
cs = ax.contour(xc, zc, np.log10(np.maximum(img, 1e-6)), levels=[-3, -2, -1, 0],
                colors="w", linewidths=0.5)
ax.clabel(cs, fmt=lambda v: f"$10^{{{v:.0f}}}$", fontsize=5)
ax.set_ylim(8, 0)
ax.set_aspect("equal")
ax.set_xlabel("$x$ (mm)")
ax.set_ylabel("Depth $z$ (mm)")
cb = fig.colorbar(im, ax=ax, shrink=0.6)
cb.set_label("log$_{10}$ fluence (mm$^{-2}$ per W)")
ax.set_title("Pencil beam on a semi-infinite tissue")
fig.savefig(os.path.join(here, "cm05_fluence_map.png"))

# CM5 : bruit statistique en 1/sqrt(N) -----------------------------------------
w, rho = res["exit_w"], res["exit_rho"]
targets = {"total diffuse reflectance $R_d$": np.ones_like(rho, bool),
           "$R(\\rho)$, 4.5 < $\\rho$ < 5.5 mm": (rho > 4.5) & (rho < 5.5)}
sizes = np.array([100, 300, 1000, 3000])
fig, ax = plt.subplots(figsize=(3.4, 2.4), layout="constrained")
for (name, sel), col in zip(targets.items(), ("tab:blue", "tab:orange")):
    contrib = np.where(sel, w, 0.0)
    rel = []
    for n in sizes:
        m = contrib[: (N // n) * n].reshape(-1, n).mean(axis=1)
        rel.append(m.std(ddof=1) / m.mean())
    rel = np.array(rel)
    ax.loglog(sizes, rel, "o", color=col, label=name)
    ax.loglog(sizes, rel[0] * np.sqrt(sizes[0] / sizes), "--", lw=0.6, color=col)
ax.set_xlabel("Number of photon packets $N$")
ax.set_ylabel("Relative standard deviation")
ax.set_title("Statistical noise (dashed: $\\propto 1/\\sqrt{N}$)")
ax.legend()
fig.savefig(os.path.join(here, "cm05_noise.png"))

# CM5 : trajets de quelques paquets -------------------------------------------
few = simulate(4, 0.05, 1.0, 0.8, rho_edges, n_tracks=4, seed=4)
fig, ax = plt.subplots(figsize=(4.2, 2.8), layout="constrained")
ax.axhspan(0, 20, color="#f6d8cf", lw=0)
for k, tr in few["tracks"].items():
    ax.plot(tr[:, 0], tr[:, 2], lw=0.7, marker="o", ms=1.2)
ax.annotate("", xy=(0, 0), xytext=(0, -1.5), arrowprops=dict(arrowstyle="-|>", color="tab:red"))
ax.set_ylim(14, -2)
ax.set_xlim(-12, 12)
ax.set_aspect("equal")
ax.set_xlabel("$x$ (mm)")
ax.set_ylabel("Depth $z$ (mm)")
ax.set_title("Four photon packets ($\\mu_a$ = 0.05, $\\mu_s$ = 1 mm$^{-1}$, g = 0.8)")
fig.savefig(os.path.join(here, "cm05_paths.png"))
print("R_d =", w.sum() / N)
