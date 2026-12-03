"""Figures du CM4 : ETR, approximation de la diffusion et ses solutions."""
import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Circle, Rectangle
import style  # noqa: F401
from mc import diffusion_params, farrell_R, tpsf_R

here = os.path.dirname(os.path.abspath(__file__))


def arrow(ax, p, q, color="k", lw=1.0, ls="-", ms=8):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=ms,
                                 color=color, lw=lw, ls=ls))


# Bilan de l'ETR dans un cylindre élémentaire -----------------------------------
fig, ax = plt.subplots(figsize=(5.2, 2.6), layout="constrained")
x0, x1, h = 2.0, 6.0, 1.0
ax.add_patch(Rectangle((x0, -h), x1 - x0, 2 * h, fc="#f6d8cf", ec="k", lw=0.7))
ax.text(x1 - 0.1, -h + 0.12, "volume $dA\\,ds$", ha="right", fontsize=6.5)
arrow(ax, (0.3, 0), (x0, 0), "tab:red", 1.5)
ax.text(0.3, 0.2, "$L(\\mathbf{r}, \\hat{\\mathbf{s}})$", fontsize=7)
arrow(ax, (x1, 0), (7.9, 0), "tab:red", 1.5)
ax.text(6.3, 0.2, "$L + dL$", fontsize=7)
ax.text(7.95, -0.05, "$\\hat{\\mathbf{s}}$", fontsize=7, va="center")
# absorption
ax.plot([2.7], [0.45], marker="*", ms=8, color="tab:brown")
ax.text(2.7, 1.3, "absorption\n$-\\mu_a L$", ha="center", fontsize=6.5, color="tab:brown")
# perte par diffusion
arrow(ax, (3.9, -0.1), (4.5, -1.7), "tab:blue", 0.9)
ax.text(4.65, -1.85, "out-scattering $-\\mu_s L$", fontsize=6.5, color="tab:blue")
# gain par diffusion
for ang in (40, 75, 110):
    a = np.radians(ang)
    p = (5.0 + 1.5 * np.cos(a), 0.2 + 1.5 * np.sin(a))
    arrow(ax, p, (5.0, 0.2), "tab:green", 0.8)
ax.text(5.9, 1.45, "in-scattering\n$\\mu_s \\int p(\\hat{\\mathbf{s}}'\\cdot\\hat{\\mathbf{s}})"
        "\\,L(\\hat{\\mathbf{s}}')\\,d\\Omega'$", fontsize=6.5, color="tab:green")
# source
ax.add_patch(Circle((3.0, -0.5), 0.12, color="tab:orange"))
ax.text(1.0, -1.6, "source $S$", fontsize=6.5, color="tab:orange")
arrow(ax, (1.9, -1.45), (2.88, -0.58), "tab:orange", 0.6)
ax.set_xlim(0, 8.6)
ax.set_ylim(-2.2, 2.2)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig(os.path.join(here, "cm04_rte_balance.png"))

# Fluence en milieu infini -----------------------------------------------------
r = np.linspace(0.05, 30, 600)              # mm
musp = 1.0                                  # mm^-1
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(5.6, 2.4), layout="constrained")
for mua in (0.001, 0.01, 0.05):
    D = 1 / (3 * (mua + musp))
    mueff = np.sqrt(mua / D)
    phi = np.exp(-mueff * r) / (4 * np.pi * D * r)
    ax1.semilogy(r, phi, label=f"$\\mu_a$ = {mua:g} mm$^{{-1}}$")
    ax2.semilogy(r, r * phi, label=f"slope $-\\mu_{{eff}}$ = {-mueff:.3f} mm$^{{-1}}$")
ax1.set_xlabel("Distance $r$ (mm)")
ax1.set_ylabel("$\\Phi(r)$ (mm$^{-2}$, per W)")
ax1.set_title(f"Point source, infinite medium, $\\mu_s'$ = {musp:g} mm$^{{-1}}$")
ax1.legend()
ax2.set_xlabel("Distance $r$ (mm)")
ax2.set_ylabel("$r\\,\\Phi(r)$ (mm$^{-1}$, per W)")
ax2.set_title("$r\\,\\Phi$ decreases as $e^{-\\mu_{eff} r}$")
ax2.legend()
fig.savefig(os.path.join(here, "cm04_fluence_infinite.png"))

# Sources réelle et image, frontière extrapolée --------------------------------
mua, musp = 0.01, 1.0
D, mueff, z0, zb = diffusion_params(mua, musp, 1.4)
fig, ax = plt.subplots(figsize=(4.4, 3.4), layout="constrained")
ax.axhspan(0, 9, color="#f6d8cf", lw=0)
ax.axhline(0, color="k", lw=0.8)
ax.axhline(-zb, color="0.4", lw=0.7, ls="--")
ax.text(8.3, 0.45, "tissue surface, $z = 0$", fontsize=6.5)
ax.text(7.6, -zb - 0.15, "extrapolated boundary,\n$z = -z_b$, $\\Phi = 0$", fontsize=6.5)
arrow(ax, (0, -1.9), (0, -0.05), "tab:red", 1.4)
ax.text(-0.25, -1.5, "pencil\nbeam", fontsize=6.5, ha="right")
ax.plot([0], [z0], "o", color="tab:red", ms=6)
ax.text(0.3, z0 + 0.1, f"isotropic source, $z_0 = 1/\\mu_t'$ = {z0:.2f} mm", fontsize=6.5,
        va="center")
ax.plot([0], [-(z0 + 2 * zb)], "o", mfc="w", mec="tab:blue", ms=6)
ax.text(0.3, -(z0 + 2 * zb), "image source (negative), $z = -(z_0 + 2z_b)$", fontsize=6.5,
        va="center", color="tab:blue")
rho = 7.0
ax.plot([rho], [0], "s", color="0.2", ms=5)
ax.text(rho, 0.6, "detector", ha="center", fontsize=6.5)
ax.plot([0, rho], [z0, 0], color="tab:red", lw=0.6, ls=":")
ax.plot([0, rho], [-(z0 + 2 * zb), 0], color="tab:blue", lw=0.6, ls=":")
ax.text(3.6, 0.9, "$r_1$", fontsize=7, color="tab:red")
ax.text(3.6, -3.3, "$r_2$", fontsize=7, color="tab:blue")
ax.set_xlim(-2.5, 14)
ax.set_ylim(4.5, -6)
ax.set_xlabel("$\\rho$ (mm)")
ax.set_ylabel("$z$ (mm)")
ax.set_title(f"$\\mu_s'$ = {musp:g} mm$^{{-1}}$, n = 1.4: $D$ = {D:.2f} mm, $z_b$ = {zb:.2f} mm")
fig.savefig(os.path.join(here, "cm04_dipole.png"))

# Réflectance résolue spatialement ---------------------------------------------
rho = np.linspace(0.5, 25, 400)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(5.6, 2.4), sharey=True, layout="constrained")
for mua in (0.002, 0.01, 0.05):
    ax1.semilogy(rho, farrell_R(rho, mua, 1.0, 1.4), label=f"$\\mu_a$ = {mua:g}")
ax1.set_title("$\\mu_s'$ = 1 mm$^{-1}$")
for musp_ in (0.5, 1.0, 2.0):
    ax2.semilogy(rho, farrell_R(rho, 0.01, musp_, 1.4), label=f"$\\mu_s'$ = {musp_:g}")
ax2.set_title("$\\mu_a$ = 0.01 mm$^{-1}$")
for ax in (ax1, ax2):
    ax.set_xlabel("Source-detector distance $\\rho$ (mm)")
    ax.legend(title="mm$^{-1}$")
ax1.set_ylabel("$R(\\rho)$ (mm$^{-2}$)")
ax1.set_ylim(1e-8, 1)
fig.savefig(os.path.join(here, "cm04_reflectance.png"))

# Réflectance résolue en temps -------------------------------------------------
t = np.linspace(5, 4000, 1000)                # ps
fig, ax = plt.subplots(figsize=(3.6, 2.4), layout="constrained")
for mua in (0.005, 0.01, 0.02):
    R = tpsf_R(20.0, t, mua, 1.0, n=1.4, n_rel=1.4)
    ax.semilogy(t, R / R.max(), label=f"$\\mu_a$ = {mua:g} mm$^{{-1}}$")
ax.set_ylim(1e-3, 1.5)
ax.set_xlabel("Time $t$ (ps)")
ax.set_ylabel("$R(\\rho, t)$ (normalised)")
ax.set_title("TPSF, $\\rho$ = 20 mm, $\\mu_s'$ = 1 mm$^{-1}$, n = 1.4")
ax.legend()
fig.savefig(os.path.join(here, "cm04_tpsf.png"))
