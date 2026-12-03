"""Figures du CM1 : atténuation balistique et diffuse."""
import os
import numpy as np
import matplotlib.pyplot as plt
import style  # noqa: F401  (style commun du dépôt)

here = os.path.dirname(os.path.abspath(__file__))

mu_a, mu_s, g = 0.1, 100.0, 0.9          # cm^-1, tissu mou typique en NIR
mu_s_p = mu_s * (1 - g)
mu_eff = np.sqrt(3 * mu_a * (mu_a + mu_s_p))

z = np.linspace(0, 3, 500)               # cm
fig, ax = plt.subplots(figsize=(3.6, 2.4), layout="constrained")
ax.semilogy(10 * z, np.exp(-(mu_a + mu_s) * z), label="ballistic, $e^{-\\mu_t z}$")
ax.semilogy(10 * z, np.exp(-mu_eff * z), label="diffuse, $e^{-\\mu_{eff} z}$")
ax.semilogy(10 * z, np.exp(-mu_a * z), "--", label="absorption only, $e^{-\\mu_a z}$")
ax.set_ylim(1e-12, 2)
ax.set_xlabel("Depth $z$ (mm)")
ax.set_ylabel("Relative intensity")
ax.set_title(f"$\\mu_a$={mu_a} cm$^{{-1}}$, $\\mu_s$={mu_s:g} cm$^{{-1}}$, g={g}")
ax.legend()
fig.savefig(os.path.join(here, "cm01_attenuation.png"))

# Réflexion de Fresnel ---------------------------------------------------------
from matplotlib.patches import FancyArrowPatch, Rectangle, Circle
from hemoglobin import mua_blood_spectrum, load_water, mua_melanosome


def fresnel(n1, n2, theta_i):
    """Réflectances en intensité R_s, R_p (onde plane, milieux non absorbants)."""
    sin_t = n1 / n2 * np.sin(theta_i)
    cos_i = np.cos(theta_i)
    cos_t = np.sqrt(np.clip(1 - sin_t**2, 0, None))
    rs = (n1 * cos_i - n2 * cos_t) / (n1 * cos_i + n2 * cos_t)
    rp = (n2 * cos_i - n1 * cos_t) / (n2 * cos_i + n1 * cos_t)
    Rs, Rp = rs**2, rp**2
    tir = sin_t >= 1                      # réflexion totale interne
    Rs[tir], Rp[tir] = 1, 1
    return Rs, Rp


n_t = 1.4
th = np.radians(np.linspace(0, 89.9, 900))
fig, axs = plt.subplots(1, 2, figsize=(5.6, 2.4), sharey=True, layout="constrained")
for ax, (n1, n2, title) in zip(axs, [(1.0, n_t, f"Air → tissue (n = {n_t})"),
                                     (n_t, 1.0, f"Tissue (n = {n_t}) → air")]):
    Rs, Rp = fresnel(n1, n2, th)
    deg = np.degrees(th)
    ax.plot(deg, Rs, label="$R_s$ (TE)")
    ax.plot(deg, Rp, label="$R_p$ (TM)")
    ax.plot(deg, (Rs + Rp) / 2, "k", label="unpolarised")
    brewster = np.degrees(np.arctan(n2 / n1))
    ax.axvline(brewster, color="0.5", lw=0.5, ls=":")
    ax.text(brewster - 1, 0.55, f"Brewster\n{brewster:.1f}°", ha="right", fontsize=6, color="0.3")
    if n1 > n2:
        crit = np.degrees(np.arcsin(n2 / n1))
        ax.axvline(crit, color="0.5", lw=0.5, ls="--")
        ax.text(crit + 1, 0.3, f"critical\n{crit:.1f}°", fontsize=6, color="0.3")
    ax.set_title(title)
    ax.set_xlabel("Angle of incidence (°)")
    ax.set_xlim(0, 90)
    ax.set_xticks(range(0, 91, 15))
axs[0].set_ylabel("Reflectance")
axs[0].legend(loc="upper left")
R0 = ((n_t - 1) / (n_t + 1)) ** 2
axs[0].annotate(f"$R(0)$ = {100*R0:.1f} %", xy=(0, R0), xytext=(10, 0.2),
                fontsize=6, arrowprops=dict(arrowstyle="->", lw=0.5))
fig.savefig(os.path.join(here, "cm01_fresnel.png"))

# Fenêtre thérapeutique ------------------------------------------------------
lam_hb, mua_oxy = mua_blood_spectrum(1.0)
_, mua_deoxy = mua_blood_spectrum(0.0)
lam_w, mua_w = load_water()
sel = lam_hb >= 400
lam = lam_hb[sel]

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(3.6, 4.2), sharex=True, layout="constrained")
for ax in (ax1, ax2):
    ax.axvspan(650, 950, color="tab:green", alpha=0.08, lw=0)
ax1.semilogy(lam, mua_oxy[sel], color="tab:red", label="oxygenated blood")
ax1.semilogy(lam, mua_deoxy[sel], color="tab:blue", label="deoxygenated blood")
ax1.semilogy(lam_w, mua_w, color="tab:cyan", label="water")
ax1.semilogy(lam, mua_melanosome(lam), color="tab:brown", label="melanosome")
ax1.set_ylabel("$\\mu_a$ (cm$^{-1}$)")
ax1.set_ylim(1e-6, 5e3)
ax1.text(800, 2e3, "therapeutic window", ha="center", fontsize=6, color="tab:green")
ax1.legend(loc="lower right", ncol=2)

# Tissu générique : 2 % de sang à S = 75 %, 70 % d'eau,
# mu_s' = 20 (lambda/500)^-1.3 cm^-1
B, S, W = 0.02, 0.75, 0.70
mua_t = B * mua_blood_spectrum(S, lam) + W * np.interp(lam, lam_w, mua_w)
musp = 20.0 * (lam / 500.0) ** -1.3
delta = 1 / np.sqrt(3 * mua_t * (mua_t + musp))
ax2.semilogy(lam, 10 * delta, "k")
ax2.set_ylabel("Penetration depth $\\delta$ (mm)")
ax2.set_xlabel("Wavelength (nm)")
ax2.set_title("Generic soft tissue: 2 % blood (S = 75 %), 70 % water,\n"
              "$\\mu_s' = 20\\,(\\lambda/500\\,nm)^{-1.3}$ cm$^{-1}$")
ax2.set_xlim(400, 1000)
fig.savefig(os.path.join(here, "cm01_therapeutic_window.png"))

# Schéma des interactions lumière-tissu ---------------------------------------
def arrow(ax, p, q, color="k", lw=1, style="-|>", ls="-"):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=7,
                                 color=color, lw=lw, ls=ls))


fig, ax = plt.subplots(figsize=(5.0, 3.0), layout="constrained")
ax.add_patch(Rectangle((0, -6), 10, 6, color="#f6d8cf", lw=0))
ax.axhline(0, color="k", lw=0.7)
ax.text(0.15, 0.25, "air, $n$ = 1", fontsize=7)
ax.text(0.15, -0.45, "tissue, $n$ ≈ 1.4", fontsize=7)

# faisceau incident, réflexion spéculaire, réfraction
arrow(ax, (1.3, 2.6), (2.5, 0.02), "tab:red", 1.6)
arrow(ax, (2.5, 0.0), (3.7, 2.6), "tab:red", 0.6, ls="--")
ax.text(3.6, 2.0, "specular\nreflection (≈ 3 %)", fontsize=6)
ax.text(0.5, 2.0, "incident\nbeam", fontsize=6)

# trajet diffus : marche aléatoire déterministe pour le schéma
rng = np.random.default_rng(3)
pts = [np.array([2.5, 0.0]), np.array([2.95, -1.0])]
for _ in range(14):
    step = rng.normal(0, 0.55, 2)
    nxt = pts[-1] + step
    nxt[1] = min(nxt[1], -0.25)
    pts.append(nxt)
pts.append(np.array([pts[-1][0] + 0.4, 0.0]))
pts = np.array(pts)
ax.plot(pts[:, 0], pts[:, 1], color="tab:red", lw=0.7)
for p in pts[1:-1]:
    ax.add_patch(Circle(p, 0.06, color="0.3"))
arrow(ax, pts[-1], pts[-1] + np.array([0.3, 1.1]), "tab:red", 0.8)
ax.text(pts[-1][0] + 0.4, 1.0, "diffuse\nreflectance", fontsize=6)
ax.text(1.0, -3.9, "multiple\nscattering", fontsize=6, color="0.3")

# trajet balistique
arrow(ax, (2.5, 0.0), (3.4, -5.8), "tab:orange", 0.8, ls=":")
ax.text(3.5, -5.6, "ballistic photons\n($e^{-\\mu_t z}$)", fontsize=6, color="tab:orange")

# absorption
ax.plot([6.6], [-3.0], marker="*", ms=9, color="tab:brown")
arrow(ax, (5.6, -2.3), (6.5, -2.95), "tab:red", 0.8)
ax.text(6.8, -3.15, "absorption → heat,\nphotochemistry", fontsize=6)

# fluorescence
ax.add_patch(Circle((7.0, -1.3), 0.12, color="tab:green"))
arrow(ax, (6.0, -0.8), (6.88, -1.25), "tab:red", 0.8)
xs = np.linspace(7.1, 8.4, 60)
ax.plot(xs, -1.3 + 0.12 * np.sin(14 * (xs - 7.1)) + 0.8 * (xs - 7.1), color="tab:green", lw=0.8)
arrow(ax, (8.3, -0.3), (8.5, 0.25), "tab:green", 0.8)
ax.text(8.0, -1.9, "fluorescence\n($\\lambda_m > \\lambda_x$)", fontsize=6, color="tab:green")

ax.set_xlim(0, 10)
ax.set_ylim(-6, 3)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig(os.path.join(here, "cm01_interactions.png"))
