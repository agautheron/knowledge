"""Figures du CM3 : fonction de phase, Mie, spectres de diffusion réduite."""
import os
import numpy as np
import matplotlib.pyplot as plt
import miepython
import style  # noqa: F401

here = os.path.dirname(os.path.abspath(__file__))

# Henyey-Greenstein -----------------------------------------------------------
def henyey_greenstein(cos_theta, g):
    return (1 - g**2) / (1 + g**2 - 2 * g * cos_theta) ** 1.5 / (4 * np.pi)

theta = np.linspace(0, 2 * np.pi, 721)
fig, ax = plt.subplots(figsize=(3.2, 3.0), subplot_kw={"projection": "polar"},
                       layout="constrained")
for g in (0.0, 0.5, 0.8, 0.9):
    p = henyey_greenstein(np.cos(theta), g)
    ax.plot(theta, p / p.max(), label=f"g = {g}")
ax.set_rticks([0.5, 1])
ax.set_title("Henyey-Greenstein phase function\n(each curve normalised to its maximum)")
ax.legend(loc="lower left", bbox_to_anchor=(-0.15, -0.15))
fig.savefig(os.path.join(here, "cm03_henyey_greenstein.png"))

# Mie : efficacité et anisotropie en fonction du diamètre ---------------------
wavelength = 0.8                         # µm, dans le vide
n_med, n_sph = 1.35, 1.45                # cytoplasme / organite (ordre de grandeur)
d = np.logspace(-2, 1.3, 400)            # µm
qext, qsca, qback, g = miepython.efficiencies(n_sph, d, wavelength, n_env=n_med)
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(3.4, 3.4), sharex=True,
                               layout="constrained")
ax1.loglog(d, qsca)
ax1.set_ylabel("$Q_{sca}$")
ax1.set_title(f"Sphere n={n_sph} in n={n_med}, $\\lambda$={wavelength*1e3:.0f} nm")
ax2.semilogx(d, g)
ax2.set_ylabel("Anisotropy g")
ax2.set_xlabel("Sphere diameter (µm)")
for ax in (ax1, ax2):
    ax.axvspan(1e-2, 0.1, color="0.9", lw=0)
ax2.text(0.012, 0.85, "Rayleigh", fontsize=6)
fig.savefig(os.path.join(here, "cm03_mie_size.png"))

# Rayleigh vs grosses sphères : dépendance spectrale -------------------------
lam = np.linspace(0.45, 1.0, 120)        # µm
fig, ax = plt.subplots(figsize=(3.4, 2.3), layout="constrained")
for diam in (0.05, 0.3, 1.0, 5.0):
    _, qs, _, gg = miepython.efficiencies(n_sph, diam, lam, n_env=n_med)
    musp = qs * (1 - gg)
    ax.loglog(lam * 1e3, musp / musp[0], label=f"d = {diam:g} µm")
ax.loglog(lam * 1e3, (lam / lam[0]) ** -4, "k:", lw=0.7, label="$\\lambda^{-4}$")
ax.set_xlabel("Wavelength (nm)")
ax.set_ylabel("$\\mu_s'(\\lambda)/\\mu_s'(450\\,nm)$")
ax.set_xticks([500, 600, 700, 800, 900, 1000])
ax.xaxis.set_major_formatter(plt.ScalarFormatter())
ax.xaxis.set_minor_formatter(plt.NullFormatter())
ax.legend()
fig.savefig(os.path.join(here, "cm03_mie_spectra.png"))

# Loi de puissance tissulaire -----------------------------------------------
lam_nm = np.linspace(400, 1000, 200)
fig, ax = plt.subplots(figsize=(3.4, 2.3), layout="constrained")
a = 20.0                                 # cm^-1 à 500 nm, valeur illustrative
for b in (0.5, 1.0, 1.5, 2.5, 4.0):
    ax.plot(lam_nm, a * (lam_nm / 500) ** -b, label=f"b = {b}")
ax.set_xlabel("Wavelength (nm)")
ax.set_ylabel("$\\mu_s'$ (cm$^{-1}$)")
ax.set_title("$\\mu_s' = a\\,(\\lambda/500\\,nm)^{-b}$, a = 20 cm$^{-1}$")
ax.legend()
fig.savefig(os.path.join(here, "cm03_power_law.png"))
