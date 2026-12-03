"""Figures du CM2 : loi de Beer-Lambert et hémoglobine."""
import os
import numpy as np
import matplotlib.pyplot as plt
import style  # noqa: F401
from hemoglobin import (EPSILON, mua_blood, load_hemoglobin,
                        mua_blood_spectrum, load_water)

here = os.path.dirname(os.path.abspath(__file__))

# Beer-Lambert ----------------------------------------------------------------
z = np.linspace(0, 5, 300)               # cm
fig, ax = plt.subplots(figsize=(3.4, 2.3), layout="constrained")
for mu_a in (0.1, 0.5, 1, 5):
    ax.plot(z, np.exp(-mu_a * z), label=f"$\\mu_a$ = {mu_a:g} cm$^{{-1}}$")
ax.axhline(np.exp(-1), color="0.5", lw=0.5, ls=":")
ax.text(4.9, np.exp(-1) + 0.02, "1/e", ha="right", fontsize=6, color="0.4")
ax.set_xlabel("Path length $z$ (cm)")
ax.set_ylabel("$I(z)/I_0$")
ax.legend()
fig.savefig(os.path.join(here, "cm02_beer_lambert.png"))

# Spectres de l'hémoglobine (Prahl) --------------------------------------------
lam_hb, eps_o, eps_d = load_hemoglobin()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(5.6, 2.4), layout="constrained")
ax1.semilogy(lam_hb, eps_o, color="tab:red", label="HbO$_2$")
ax1.semilogy(lam_hb, eps_d, color="tab:blue", label="Hb")
for x, txt in [(415, "Soret"), (560, "Q bands")]:
    ax1.text(x, 6e5, txt, ha="center", fontsize=6, color="0.3")
ax1.axvspan(600, 1000, color="0.92", lw=0)
ax1.set_xlim(250, 1000)
ax1.set_ylim(1e2, 1.5e6)
ax1.set_xlabel("Wavelength (nm)")
ax1.set_ylabel("$\\varepsilon$ (cm$^{-1}$ M$^{-1}$)")
ax1.legend(loc="upper right")
sel = lam_hb >= 600
ax2.plot(lam_hb[sel], eps_o[sel], color="tab:red", label="HbO$_2$")
ax2.plot(lam_hb[sel], eps_d[sel], color="tab:blue", label="Hb")
lam_pts = np.array(sorted(EPSILON))
pts = np.array([EPSILON[l] for l in lam_pts])
ax2.plot(lam_pts, pts[:, 0], "o", color="tab:red", mfc="w")
ax2.plot(lam_pts, pts[:, 1], "s", color="tab:blue", mfc="w")
# point isobestique proche infrarouge
d = eps_o[sel] - eps_d[sel]
i = np.where(np.diff(np.sign(d)))[0][-1]
l_iso = np.interp(0, d[i:i + 2], lam_hb[sel][i:i + 2])
ax2.axvline(l_iso, color="0.5", lw=0.5, ls=":")
ax2.text(l_iso + 4, 2600, f"isosbestic\n≈ {l_iso:.0f} nm", fontsize=6, color="0.3")
ax2.set_xlim(600, 1000)
ax2.set_ylim(0, 3500)
ax2.set_xlabel("Wavelength (nm)")
ax2.set_title("Red and near infrared (linear scale)")
fig.savefig(os.path.join(here, "cm02_hemoglobin_spectra.png"))

# Sang total : mu_a en fonction de la saturation ------------------------------
S = np.linspace(0, 1, 101)
fig, ax = plt.subplots(figsize=(3.4, 2.3), layout="constrained")
for wl in (660, 800, 940):
    ax.plot(100 * S, mua_blood(wl, S), label=f"{wl} nm")
ax.set_xlabel("Oxygen saturation $S$ (%)")
ax.set_ylabel("$\\mu_a$ of whole blood (cm$^{-1}$)")
ax.legend()
fig.savefig(os.path.join(here, "cm02_blood_saturation.png"))

# Spectre d'absorption du sang selon la saturation -----------------------------
from matplotlib.patches import Ellipse, Circle, Rectangle, FancyArrowPatch

lam = np.arange(600, 1001, 2)
fig, ax = plt.subplots(figsize=(3.6, 2.4), layout="constrained")
cmap = plt.get_cmap("coolwarm")
for S_ in (0.0, 0.25, 0.5, 0.75, 1.0):
    ax.semilogy(lam, mua_blood_spectrum(S_, lam), color=cmap(S_),
                label=f"S = {100*S_:.0f} %")
for wl in (660, 940):
    ax.axvline(wl, color="0.5", lw=0.5, ls=":")
    ax.text(wl + 4, 30, f"{wl} nm", fontsize=6, color="0.3")
ax.set_xlabel("Wavelength (nm)")
ax.set_ylabel("$\\mu_a$ of whole blood (cm$^{-1}$)")
ax.set_xlim(600, 1000)
ax.legend(loc="lower center", bbox_to_anchor=(0.62, 0.0), ncol=2)
fig.savefig(os.path.join(here, "cm02_blood_spectra.png"))

# Modèle d'absorption tissulaire -------------------------------------------------
lam_w, mua_w = load_water()
B, S_t, W = 0.02, 0.70, 0.75
mua_b = B * mua_blood_spectrum(S_t, lam)
mua_wt = W * np.interp(lam, lam_w, mua_w)
fig, ax = plt.subplots(figsize=(3.6, 2.4), layout="constrained")
ax.plot(lam, mua_b + mua_wt, "k", label="total")
ax.plot(lam, mua_b, color="tab:purple", label=f"blood (B = {100*B:.0f} %, S = {100*S_t:.0f} %)")
ax.plot(lam, mua_wt, color="tab:cyan", label=f"water (W = {100*W:.0f} %)")
ax.set_xlabel("Wavelength (nm)")
ax.set_ylabel("$\\mu_a$ (cm$^{-1}$)")
ax.set_xlim(600, 1000)
ax.set_ylim(0, None)
ax.legend()
fig.savefig(os.path.join(here, "cm02_tissue_absorption.png"))

# Photopléthysmogrammes simulés ----------------------------------------------
def pulse(t, hr=75):
    """Forme d'onde artérielle normalisée (pic systolique + onde dicrote)."""
    phi = (t * hr / 60) % 1
    rise = np.exp(-((phi - 0.2) / 0.07) ** 2)
    decay = np.exp(-(phi - 0.2) / 0.15) * (phi > 0.2)
    p = np.where(phi < 0.2, rise, decay) + 0.25 * np.exp(-((phi - 0.5) / 0.07) ** 2)
    p = p - p.min()
    return p / p.max()


t = np.linspace(0, 3, 1200)
dBL = 0.01 / mua_blood(660, 0.97)        # volume artériel pulsé x trajet (cm)
fig, axs = plt.subplots(1, 2, figsize=(5.6, 2.3), sharey=True, layout="constrained")
for ax, S_ in zip(axs, (0.97, 0.75)):
    ac = {}
    for wl, col in ((660, "tab:red"), (940, "darkred")):
        sig = np.exp(-dBL * mua_blood(wl, S_) * pulse(t))
        ac[wl] = 1 - sig.min()
        ax.plot(t, 100 * (sig - 1), color=col, label=f"{wl} nm")
    R = ac[660] / ac[940]
    ax.set_title(f"$S_aO_2$ = {100*S_:.0f} %,  R = {R:.2f}")
    ax.set_xlabel("Time (s)")
axs[0].set_ylabel("$(I - I_{DC})/I_{DC}$ (%)")
axs[0].legend(loc="lower right", ncol=2)
axs[0].set_ylim(-3.7, 0.3)
fig.savefig(os.path.join(here, "cm02_ppg.png"))

# Courbe d'étalonnage R -> SpO2 -------------------------------------------------
S_ = np.linspace(0.6, 1.0, 200)
R_th = mua_blood(660, S_) / mua_blood(940, S_)
R_emp = np.linspace(0.4, 2.0, 100)
fig, ax = plt.subplots(figsize=(3.4, 2.4), layout="constrained")
ax.plot(R_th, 100 * S_, label="Beer-Lambert, equal path lengths")
ax.plot(R_emp, np.clip(110 - 25 * R_emp, 0, 100), "--",
        label="empirical $S_pO_2 \\approx 110 - 25\\,R$")
ax.set_xlabel("Ratio of ratios $R$")
ax.set_ylabel("Saturation (%)")
ax.set_ylim(60, 101)
ax.set_xlim(0.3, 2.0)
ax.legend(loc="lower left")
fig.savefig(os.path.join(here, "cm02_ratio_calibration.png"))

# Schéma de l'oxymètre de pouls --------------------------------------------------
def arrow(ax, p, q, color="k", lw=1, ls="-"):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=7,
                                 color=color, lw=lw, ls=ls))


fig, (ax, ax2) = plt.subplots(1, 2, figsize=(5.6, 2.6), layout="constrained",
                              gridspec_kw={"width_ratios": [1, 1.25]})
ax.add_patch(Ellipse((0, 0), 4.0, 3.0, color="#f6d8cf", lw=0))
ax.add_patch(Ellipse((-0.2, -0.1), 1.6, 1.1, color="#efe6cf", lw=0.5, ec="0.6"))
ax.text(-0.2, -0.1, "bone", ha="center", va="center", fontsize=6)
ax.add_patch(Circle((0.95, 0.55), 0.22, color="tab:red"))
ax.add_patch(Circle((0.95, 0.55), 0.32, fill=False, ec="tab:red", lw=0.6, ls="--"))
ax.text(1.35, 0.85, "artery\n(pulsatile)", fontsize=6, color="tab:red")
ax.add_patch(Circle((0.9, -0.75), 0.2, color="tab:blue"))
ax.text(1.2, -1.05, "vein", fontsize=6, color="tab:blue")
ax.add_patch(Rectangle((-0.55, 1.5), 0.4, 0.25, color="tab:red"))
ax.add_patch(Rectangle((0.1, 1.5), 0.4, 0.25, color="darkred"))
ax.text(-0.35, 1.85, "660", ha="center", fontsize=6)
ax.text(0.3, 1.85, "940 nm", ha="center", fontsize=6)
ax.text(-1.9, 1.6, "LEDs", fontsize=6)
ax.add_patch(Rectangle((-0.3, -1.75), 0.6, 0.25, color="0.25"))
ax.text(0.45, -1.75, "photodiode", fontsize=6)
for x0, x1 in ((-0.35, -0.1), (0.3, 0.1)):
    arrow(ax, (x0, 1.45), (x1, -1.45), "tab:red" if x0 < 0 else "darkred", 0.7, "--")
ax.set_xlim(-2.2, 2.2)
ax.set_ylim(-2.0, 2.1)
ax.set_aspect("equal")
ax.axis("off")

# Décomposition de l'absorbance au cours du temps
tt = np.linspace(0, 3, 600)
layers = [("tissue, bone", 1.0, "#f6d8cf"), ("venous blood", 0.45, "tab:blue"),
          ("arterial blood (constant)", 0.45, "#e88a8a")]
base = np.zeros_like(tt)
for name, h, col in layers:
    ax2.fill_between(tt, base, base + h, color=col, lw=0, alpha=0.8)
    ax2.text(0.05, base[0] + h / 2, name, va="center", fontsize=6)
    base = base + h
puls = 0.35 * pulse(tt)
ax2.fill_between(tt, base, base + puls, color="tab:red", lw=0)
ax2.text(0.05, base[0] + 0.5, "arterial blood (pulsatile)", fontsize=6, color="tab:red")
ax2.annotate("", xy=(2.95, base[0]), xytext=(2.95, 0),
             arrowprops=dict(arrowstyle="<->", lw=0.6))
ax2.text(2.9, base[0] / 2, "DC", ha="right", fontsize=7)
ax2.annotate("AC", xy=(1.0, base[0] + 0.35), xytext=(1.25, base[0] + 0.62),
             fontsize=7, arrowprops=dict(arrowstyle="->", lw=0.6))
ax2.set_xlim(0, 3)
ax2.set_ylim(0, base[0] + 0.8)
ax2.set_xlabel("Time (s)")
ax2.set_ylabel("Absorbance (a.u.)")
ax2.set_yticks([])
fig.savefig(os.path.join(here, "cm02_pulse_oximeter.png"))

# TD1 : longueurs d'onde du tableau de données ----------------------------------
fig, ax = plt.subplots(figsize=(3.6, 2.3), layout="constrained")
sel = (lam_hb >= 600) & (lam_hb <= 1000)
ax.plot(lam_hb[sel], eps_o[sel], color="tab:red", label="HbO$_2$")
ax.plot(lam_hb[sel], eps_d[sel], color="tab:blue", label="Hb")
for wl in sorted(EPSILON):
    ax.axvline(wl, color="0.5", lw=0.5, ls=":")
    ax.text(wl, 3550, f"{wl}", ha="center", fontsize=6, color="0.3")
ax.set_xlim(600, 1000)
ax.set_ylim(0, 3400)
ax.set_xlabel("Wavelength (nm)")
ax.set_ylabel("$\\varepsilon$ (cm$^{-1}$ M$^{-1}$)")
ax.legend(loc="center right")
fig.savefig(os.path.join(here, "td1_wavelengths.png"))
