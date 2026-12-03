"""Figures du CM2 : loi de Beer-Lambert et hémoglobine."""
import os
import numpy as np
import matplotlib.pyplot as plt
import style  # noqa: F401
from hemoglobin import EPSILON, mua_blood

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

# Hémoglobine NIR -------------------------------------------------------------
lam = np.array(sorted(EPSILON))
eps = np.array([EPSILON[l] for l in lam])
fig, ax = plt.subplots(figsize=(3.4, 2.3), layout="constrained")
ax.semilogy(lam, eps[:, 0], "o-", color="tab:red", label="HbO$_2$")
ax.semilogy(lam, eps[:, 1], "s-", color="tab:blue", label="Hb")
ax.axvline(800, color="0.5", lw=0.5, ls=":")
ax.text(803, 2500, "≈ isosbestic", fontsize=6, color="0.4")
ax.set_xlabel("Wavelength (nm)")
ax.set_ylabel("$\\varepsilon$ (cm$^{-1}$ M$^{-1}$)")
ax.set_title("Tabulated points (Prahl, OMLC)")
ax.legend()
fig.savefig(os.path.join(here, "cm02_hemoglobin_nir.png"))

# Sang total : mu_a en fonction de la saturation ------------------------------
S = np.linspace(0, 1, 101)
fig, ax = plt.subplots(figsize=(3.4, 2.3), layout="constrained")
for wl in (660, 800, 940):
    ax.plot(100 * S, mua_blood(wl, S), label=f"{wl} nm")
ax.set_xlabel("Oxygen saturation $S$ (%)")
ax.set_ylabel("$\\mu_a$ of whole blood (cm$^{-1}$)")
ax.legend()
fig.savefig(os.path.join(here, "cm02_blood_saturation.png"))
