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

# Fonctions de phase de Mie selon la taille ----------------------------------
m_rel = n_sph / n_med
lam_med = wavelength / n_med               # µm, longueur d'onde dans le milieu
mu = np.cos(theta)
fig, ax = plt.subplots(figsize=(3.4, 3.6), subplot_kw={"projection": "polar"},
                       layout="constrained")
for diam in (0.05, 0.5, 2.0):
    x = np.pi * diam / lam_med
    p = 4 * np.pi * miepython.i_unpolarized(m_rel, x, mu, norm="one")
    _, _, _, gg = miepython.efficiencies(n_sph, diam, wavelength, n_env=n_med)
    ax.plot(theta, np.log10(p) + 3, label=f"d = {diam:g} µm (x = {x:.2g}, g = {gg:.2f})")
ax.set_rticks([1, 2, 3, 4, 5])
ax.set_yticklabels(["$10^{-2}$", "$10^{-1}$", "1", "10", "$10^{2}$"], fontsize=5)
ax.set_rlim(0, 5.6)
ax.set_rlabel_position(112)
ax.set_thetagrids(range(0, 360, 45),
                  [f"{t}°" if t != 270 else "" for t in range(0, 360, 45)])
ax.set_title("Mie phase functions $p(\\theta)$, log radial scale\n"
             f"(n = {n_sph} in {n_med}, $\\lambda$ = {wavelength*1e3:.0f} nm)")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.06))
fig.savefig(os.path.join(here, "cm03_mie_phase.png"))

# Régimes de diffusion et tailles des structures -------------------------------
fig, ax = plt.subplots(figsize=(5.4, 1.9), layout="constrained")
x_of = lambda d: np.pi * d / lam_med        # paramètre de taille
lims = [(1e-3, 0.1, "Rayleigh\n$x \\ll 1$\n$\\sigma_s \\propto \\lambda^{-4}$\ng ≈ 0", "#dbe9f6"),
        (0.1, 30, "Mie\n$x \\sim 1$–$100$, forward scattering", "#fde3c8"),
        (30, 1e3, "geometrical\noptics", "#e3f1d8")]
for a, b, txt, col in lims:
    ax.axvspan(a, b, color=col, lw=0)
    ax.text(np.sqrt(max(a, 1e-2) * b), 1.5, txt, ha="center", va="center", fontsize=6)
structs = [("membranes,\ncollagen fibrils", 0.01, 0.1), ("mitochondria", 0.5, 2),
           ("collagen fibres", 1, 10), ("nuclei", 5, 10), ("adipocytes", 20, 100),
           ("red blood cells", 7, 8)]
for k, (name, a, b) in enumerate(structs):
    y = 0.95 - 0.17 * (k % 5)
    ax.plot([x_of(a), x_of(b)], [y, y], lw=3, solid_capstyle="butt", color="0.3")
    ax.text(x_of(b) * 1.15, y, name, va="center", fontsize=6)
ax.set_xscale("log")
ax.set_xlim(1e-2, 1e3)
ax.set_ylim(0.1, 1.9)
ax.set_yticks([])
ax.set_xlabel(f"Size parameter $x = \\pi d\\, n_{{med}}/\\lambda$ "
              f"($\\lambda$ = {wavelength*1e3:.0f} nm)")
fig.savefig(os.path.join(here, "cm03_scattering_regimes.png"))

# Perte de mémoire de la direction --------------------------------------------
n_ev = np.arange(0, 41)
fig, ax = plt.subplots(figsize=(3.4, 2.3), layout="constrained")
for g_ in (0.5, 0.8, 0.9, 0.95):
    ax.plot(n_ev, g_ ** n_ev, "o-", ms=2, label=f"g = {g_}")
    ax.plot([1 / (1 - g_)], [g_ ** (1 / (1 - g_))], "k|", ms=6)
ax.axhline(np.exp(-1), color="0.5", lw=0.5, ls=":")
ax.text(40, np.exp(-1) + 0.03, "1/e", ha="right", fontsize=6, color="0.4")
ax.set_xlabel("Number of scattering events $n$")
ax.set_ylabel("$\\langle\\cos\\theta_n\\rangle = g^n$")
ax.set_title("Memory of the initial direction (| marks $n = 1/(1-g)$)")
ax.legend()
fig.savefig(os.path.join(here, "cm03_direction_memory.png"))
