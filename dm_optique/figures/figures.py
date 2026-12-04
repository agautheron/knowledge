"""Figures of the "DM Optique" course (M2 Biomedical Engineering).

Run from the repository root with ``PYTHONPATH=.`` (uses ``style.py``).
Labels use symbols only, so that the same images serve the French and
English versions of the site.
"""
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, Rectangle  # noqa: E402
from scipy.special import j1  # noqa: E402

import style  # noqa: E402,F401

OUT = Path(__file__).resolve().parent
BLUE, ORANGE, GREEN, PURPLE, GREY = ("#1f6f9f", "#d95f02", "#1b9e77",
                                     "#7b3294", "0.45")


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight", dpi=200)
    plt.close(fig)


def wavelength_to_rgb(lam_nm):
    """Approximate colour of a visible wavelength (380-780 nm)."""
    lam = np.asarray(lam_nm, dtype=float)
    r = np.zeros_like(lam)
    g = np.zeros_like(lam)
    b = np.zeros_like(lam)
    m = (lam >= 380) & (lam < 440)
    r[m], b[m] = -(lam[m] - 440) / 60, 1
    m = (lam >= 440) & (lam < 490)
    g[m], b[m] = (lam[m] - 440) / 50, 1
    m = (lam >= 490) & (lam < 510)
    g[m], b[m] = 1, -(lam[m] - 510) / 20
    m = (lam >= 510) & (lam < 580)
    r[m], g[m] = (lam[m] - 510) / 70, 1
    m = (lam >= 580) & (lam < 645)
    r[m], g[m] = 1, -(lam[m] - 645) / 65
    m = (lam >= 645) & (lam <= 780)
    r[m] = 1
    f = np.ones_like(lam)
    m = lam < 420
    f[m] = 0.3 + 0.7 * (lam[m] - 380) / 40
    m = lam > 700
    f[m] = 0.3 + 0.7 * (780 - lam[m]) / 80
    return np.stack([r * f, g * f, b * f], axis=-1)


# --- Chapitre I ---------------------------------------------------------------

def corps_noir():
    h, c, k = 6.626e-34, 3.0e8, 1.381e-23
    lam = np.linspace(0.1, 3.0, 800) * 1e-6
    fig, ax = plt.subplots(figsize=(4.4, 2.6))
    ax.axvspan(0.4, 0.7, color="0.92", lw=0)
    for T, col in ((5500, ORANGE), (4000, GREEN), (2500, BLUE)):
        b = 2 * h * c**2 / lam**5 / np.expm1(h * c / (lam * k * T))
        b /= 2 * h * c**2 / (2.898e-3 / T) ** 5 / np.expm1(
            h * c / (2.898e-3 * k))
        ax.plot(lam * 1e6, b * (T / 5500) ** 5, color=col,
                label=rf"$T = {T}$ K")
        lm = 2.898e-3 / T * 1e6
        ax.plot(lm, (T / 5500) ** 5, "o", color=col)
    ax.set_xlabel(r"$\lambda$ ($\mu$m)")
    ax.set_ylabel(r"$B_\lambda(T) / B_{\max}(5500\,\mathrm{K})$")
    ax.text(0.55, 1.03, "V", ha="center", fontsize=6, color=GREY)
    ax.legend()
    ax.grid(lw=0.3)
    save(fig, "dmo_corps_noir.png")


# --- Chapitre II --------------------------------------------------------------

def refraction():
    fig, ax = plt.subplots(figsize=(4.2, 2.8))
    i1 = np.linspace(0, 90, 400)
    s = np.sin(np.radians(i1))
    ax.plot(i1, np.degrees(np.arcsin(s / 1.5)), color=BLUE,
            label=r"$n_1 = 1,\ n_2 = 1.5$")
    il = np.degrees(np.arcsin(1 / 1.33))
    m = i1 <= il
    ax.plot(i1[m], np.degrees(np.arcsin(np.clip(1.33 * s[m], 0, 1))),
            color=ORANGE, label=r"$n_1 = 1.33,\ n_2 = 1$")
    ax.axvspan(il, 90, color=ORANGE, alpha=0.1, lw=0)
    ax.axvline(il, color=ORANGE, ls="--", lw=0.6)
    ax.text(il + 2, 20, rf"$i_\ell = {il:.1f}^\circ$", fontsize=6,
            color=ORANGE)
    ax.plot(i1, i1, color=GREY, lw=0.5, ls=":")
    ax.set_xlabel(r"$i_1$ ($^\circ$)")
    ax.set_ylabel(r"$i_2$ ($^\circ$)")
    ax.set_xlim(0, 90)
    ax.set_ylim(0, 92)
    ax.legend(loc="lower right")
    ax.grid(lw=0.3)
    save(fig, "dmo_refraction.png")


def _arrow(ax, p, q, **kw):
    kw.setdefault("color", "k")
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=7,
                                 lw=0.8, **kw))


def lentille():
    f = 2.0
    xa, yb = -3.2, 1.0
    xi = 1 / (1 / f + 1 / xa)
    yi = yb * xi / xa
    fig, ax = plt.subplots(figsize=(5.0, 2.4))
    ax.axhline(0, color=GREY, lw=0.5)
    _arrow(ax, (0, -1.7), (0, 1.7))
    _arrow(ax, (0, 1.7), (0, -1.7))
    _arrow(ax, (xa, 0), (xa, yb), color=BLUE)
    _arrow(ax, (xi, 0), (xi, yi), color=ORANGE)
    rays = [((xa, yb), (0, yb), (xi, yi)),
            ((xa, yb), (0, 0), (xi, yi)),
            ((xa, yb), (0, yi), (xi, yi))]
    for p0, p1, p2 in rays:
        ax.plot([p0[0], p1[0], p2[0] + 0.6 * (p2[0] - p1[0]) / max(
            abs(p2[0] - p1[0]), 1e-9)],
                [p0[1], p1[1], p2[1] + 0.6 * (p2[1] - p1[1]) / max(
                    abs(p2[0] - p1[0]), 1e-9)], color=GREEN, lw=0.7)
    for x, lab in ((-f, "F"), (f, "F'"), (0, "O")):
        ax.plot(x, 0, "k.", ms=3)
        ax.text(x + 0.05, -0.3, f"${lab}$", fontsize=7)
    ax.text(xa - 0.25, -0.3, "$A$", fontsize=7, color=BLUE)
    ax.text(xa - 0.25, yb, "$B$", fontsize=7, color=BLUE)
    ax.text(xi + 0.08, 0.15, "$A'$", fontsize=7, color=ORANGE)
    ax.text(xi + 0.08, yi, "$B'$", fontsize=7, color=ORANGE)
    ax.set_xlim(-4, 7.6)
    ax.set_ylim(-2.0, 1.9)
    ax.set_aspect("equal")
    ax.axis("off")
    save(fig, "dmo_lentille.png")


# --- Chapitre III : ondes et polarisation -------------------------------------

def polarisation():
    t = np.linspace(0, 2 * np.pi, 300)
    cases = [(1, 1, 0, r"$\varphi = 0$"),
             (1, 1, np.pi / 2, r"$\varphi = \pi/2,\ E_{0x} = E_{0y}$"),
             (1, 0.55, np.pi / 2, r"$\varphi = \pi/2,\ E_{0x} \neq E_{0y}$"),
             (1, 0.8, np.pi / 4, r"$\varphi = \pi/4$")]
    fig, axs = plt.subplots(1, 4, figsize=(6.4, 1.9))
    for ax, (ax0, ay0, ph, lab) in zip(axs, cases):
        ex, ey = ax0 * np.cos(t), ay0 * np.cos(t - ph)
        ax.plot(ex, ey, color=BLUE)
        k = 30
        _arrow(ax, (ex[k], ey[k]), (ex[k + 8], ey[k + 8]), color=BLUE)
        ax.axhline(0, color=GREY, lw=0.4)
        ax.axvline(0, color=GREY, lw=0.4)
        ax.set_xlim(-1.25, 1.25)
        ax.set_ylim(-1.25, 1.25)
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_xlabel("$E_x$")
        ax.set_ylabel("$E_y$")
        ax.set_title(lab, fontsize=6)
    fig.tight_layout()
    save(fig, "dmo_polarisation.png")


def fresnel():
    n1, n2 = 1.0, 1.5
    i = np.radians(np.linspace(0, 89.9, 500))
    r = np.arcsin(n1 * np.sin(i) / n2)
    rs = (n1 * np.cos(i) - n2 * np.cos(r)) / (n1 * np.cos(i) + n2 * np.cos(r))
    rp = (n2 * np.cos(i) - n1 * np.cos(r)) / (n2 * np.cos(i) + n1 * np.cos(r))
    ib = np.degrees(np.arctan(n2 / n1))
    fig, ax = plt.subplots(figsize=(4.2, 2.6))
    ax.plot(np.degrees(i), rs**2, color=BLUE, label="$R_s$")
    ax.plot(np.degrees(i), rp**2, color=ORANGE, label="$R_p$")
    ax.axvline(ib, color=GREY, ls="--", lw=0.6)
    ax.text(ib - 1, 0.6, rf"$i_B = {ib:.1f}^\circ$", fontsize=6, ha="right")
    ax.set_xlabel(r"$i$ ($^\circ$)")
    ax.set_ylabel("$R$")
    ax.set_xlim(0, 90)
    ax.set_ylim(0, 1)
    ax.legend(title=r"$n_1 = 1,\ n_2 = 1.5$")
    ax.grid(lw=0.3)
    save(fig, "dmo_fresnel.png")


# --- Chapitre III : interférences ---------------------------------------------

def young():
    D, d = 1.0, 0.5e-3
    x = np.linspace(-6e-3, 6e-3, 1200)
    lams = np.linspace(400, 700, 61)
    fig, axs = plt.subplots(2, 1, figsize=(4.6, 2.6), sharex=True)
    lam0 = 550e-9
    i_mono = 1 + np.cos(2 * np.pi * d * x / (D * lam0))
    axs[0].imshow(i_mono[None, :, None] / 2 * wavelength_to_rgb([550])[None],
                  aspect="auto", extent=(x[0] * 1e3, x[-1] * 1e3, 0, 1))
    rgb = np.zeros((x.size, 3))
    for lam in lams:
        ii = 1 + np.cos(2 * np.pi * d * x / (D * lam * 1e-9))
        rgb += ii[:, None] * wavelength_to_rgb([lam])
    rgb /= rgb.max()
    axs[1].imshow(rgb[None], aspect="auto",
                  extent=(x[0] * 1e3, x[-1] * 1e3, 0, 1))
    for ax, lab in zip(axs, (r"$\lambda = 550$ nm",
                             r"$400 < \lambda < 700$ nm")):
        ax.set_yticks([])
        ax.set_ylabel(lab, rotation=0, ha="right", va="center", fontsize=6)
    axs[1].set_xlabel(r"$x$ (mm)")
    save(fig, "dmo_young.png")


def n_fentes():
    phi = np.linspace(-1.2 * 2 * np.pi, 1.2 * 2 * np.pi, 3000)
    fig, ax = plt.subplots(figsize=(4.4, 2.5))
    for N, col in ((2, BLUE), (7, ORANGE)):
        num = np.sin(N * phi / 2) ** 2
        den = np.sin(phi / 2) ** 2
        i = np.where(den < 1e-12, N**2, num / np.maximum(den, 1e-12))
        ax.plot(phi / (2 * np.pi), i / N**2, color=col, label=f"$N = {N}$")
    ax.set_xlabel(r"$\Delta\varphi / 2\pi = d \sin\theta / \lambda$")
    ax.set_ylabel(r"$I / (N^2 a^2)$")
    ax.legend()
    ax.grid(lw=0.3)
    save(fig, "dmo_n_fentes.png")


def coherence():
    lam0, dl = 0.84, 0.05
    lc = lam0**2 / dl
    delta = np.linspace(-40, 40, 6000)
    env = np.exp(-4 * np.log(2) * (delta / lc) ** 2)
    fig, axs = plt.subplots(2, 1, figsize=(4.6, 2.8), sharex=True)
    axs[0].plot(delta, 1 + np.cos(2 * np.pi * delta / lam0), color=BLUE,
                lw=0.4)
    axs[0].set_ylabel("$I/I_0$")
    axs[0].set_title(r"$\ell_C \gg |\delta|$", fontsize=6)
    axs[1].plot(delta, 1 + env * np.cos(2 * np.pi * delta / lam0),
                color=ORANGE, lw=0.4)
    axs[1].plot(delta, 1 + env, color=GREY, lw=0.5, ls="--")
    axs[1].plot(delta, 1 - env, color=GREY, lw=0.5, ls="--")
    axs[1].annotate("", (-lc / 2, 2.15), (lc / 2, 2.15),
                    arrowprops=dict(arrowstyle="<->", lw=0.6))
    axs[1].text(0, 2.25, r"$\ell_C$", ha="center", fontsize=6)
    axs[1].set_ylim(-0.1, 2.5)
    axs[1].set_ylabel("$I/I_0$")
    axs[1].set_title(r"$\lambda_0 = 840$ nm, $\Delta\lambda = 50$ nm",
                     fontsize=6)
    axs[1].set_xlabel(r"$\delta$ ($\mu$m)")
    save(fig, "dmo_coherence.png")


def spectre_cannele():
    delta = 17.5  # um
    lam = np.linspace(480, 720, 3000)
    i = 1 + np.cos(2 * np.pi * delta * 1e3 / lam)
    p = np.arange(25, 36)
    lp = delta * 1e3 / p
    lp = lp[(lp >= 499.9) & (lp <= 700.1)]
    fig, axs = plt.subplots(2, 1, figsize=(4.6, 3.0))
    axs[0].plot(lam, i, color=BLUE)
    axs[0].plot(lp, 2 * np.ones_like(lp), "o", color=ORANGE)
    axs[0].set_xlabel(r"$\lambda$ (nm)")
    axs[0].set_ylabel(r"$I/S$")
    axs[0].set_title("(a)", fontsize=6, loc="left")
    sig = 1e3 / lam
    axs[1].plot(sig, i, color=BLUE)
    axs[1].plot(1e3 / lp, 2 * np.ones_like(lp), "o", color=ORANGE)
    axs[1].set_xlabel(r"$\sigma = 1/\lambda$ ($\mu$m$^{-1}$)")
    axs[1].set_ylabel(r"$I/S$")
    axs[1].set_title("(b)", fontsize=6, loc="left")
    for ax in axs:
        ax.grid(lw=0.3)
    fig.tight_layout()
    save(fig, "dmo_spectre_cannele.png")


# --- Chapitre III : diffraction -----------------------------------------------

def diffraction():
    u = np.linspace(-3.2, 3.2, 4000)  # a sin(theta) / lambda
    env = np.sinc(u) ** 2
    fig, axs = plt.subplots(1, 2, figsize=(6.0, 2.3), sharey=True)
    axs[0].plot(u, env, color=BLUE)
    axs[0].set_xlabel(r"$a \sin\theta / \lambda$")
    axs[0].set_ylabel(r"$I / I_0$")
    axs[0].set_title(r"$N = 1$", fontsize=6)
    axs[1].plot(u, env * np.cos(np.pi * 4 * u) ** 2, color=ORANGE)
    axs[1].plot(u, env, color=GREY, ls="--", lw=0.6)
    axs[1].set_xlabel(r"$a \sin\theta / \lambda$")
    axs[1].set_title(r"$N = 2,\ d/a = 4$", fontsize=6)
    for ax in axs:
        ax.grid(lw=0.3)
    save(fig, "dmo_diffraction.png")


def rayleigh():
    v = np.linspace(-10, 14, 3000)  # pi D sin(theta) / lambda

    def airy(x):
        x = np.where(np.abs(x) < 1e-9, 1e-9, x)
        return (2 * j1(x) / x) ** 2

    sep = 3.8317
    fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.0), sharey=True)
    for ax, s, lab in zip(axs, (1.6 * sep, sep, 0.6 * sep),
                          ("$> \\theta_c$", "$= \\theta_c$",
                           "$< \\theta_c$")):
        a1, a2 = airy(v), airy(v - s)
        ax.plot(v, a1, color=BLUE, lw=0.6)
        ax.plot(v, a2, color=ORANGE, lw=0.6)
        ax.plot(v, a1 + a2, color="k")
        ax.set_title(r"$\Delta\theta$ " + lab, fontsize=6)
        ax.set_xlabel(r"$\pi D \sin\theta / \lambda$")
        ax.grid(lw=0.3)
    axs[0].set_ylabel("$I/I_0$")
    save(fig, "dmo_rayleigh.png")


# --- Chapitre IV : lasers -----------------------------------------------------

def niveaux():
    fig, axs = plt.subplots(1, 2, figsize=(5.2, 2.4))
    schemes = [
        {"E_1": 0.0, "E_2": 0.65, "E_3": 1.0},
        {"E_0": 0.0, "E_1": 0.25, "E_2": 0.75, "E_3": 1.0},
    ]
    for ax, lev in zip(axs, schemes):
        for name, y in lev.items():
            ax.plot([0, 1], [y, y], color="k", lw=1.2)
            ax.text(1.05, y, f"${name}$", va="center", fontsize=7)
        top = max(lev.values())
        low = min(lev.values())
        _arrow(ax, (0.15, low), (0.15, top), color=BLUE)
        ax.text(0.02, 0.5 * top, "$h\\nu_p$", fontsize=6, color=BLUE,
                rotation=90, va="center")
        up = lev["E_2"]
        _arrow(ax, (0.45, top), (0.45, up), color=GREY, ls="--")
        lo = lev["E_1"]
        _arrow(ax, (0.7, up), (0.7, lo), color=ORANGE)
        ax.text(0.73, 0.5 * (up + lo), r"$h\nu$", fontsize=6, color=ORANGE)
        if "E_0" in lev:
            _arrow(ax, (0.9, lo), (0.9, low), color=GREY, ls="--")
        ax.set_xlim(-0.05, 1.3)
        ax.set_ylim(-0.08, 1.08)
        ax.axis("off")
    save(fig, "dmo_niveaux.png")


def modes_laser():
    nu = np.linspace(-3, 3, 2000)
    gain = 1.6 * np.exp(-(nu / 1.3) ** 2)
    pertes = 0.9
    fsr = 0.42
    fig, ax = plt.subplots(figsize=(4.6, 2.5))
    ax.plot(nu, gain, color=GREEN, label="$G(\\nu)$")
    ax.axhline(pertes, color=GREY, ls="--", lw=0.7)
    ax.text(2.95, pertes + 0.04, "$P$", fontsize=7, ha="right", color=GREY)
    q = np.arange(-7, 8) * fsr
    for qq in q:
        g = 1.6 * np.exp(-(qq / 1.3) ** 2)
        col = ORANGE if g > pertes else BLUE
        ax.plot([qq, qq], [0, 1.85], color=col, lw=0.8 if g > pertes
                else 0.5)
    ax.annotate("", (q[7], 1.95), (q[8], 1.95),
                arrowprops=dict(arrowstyle="<->", lw=0.6))
    ax.text(0.5 * (q[7] + q[8]), 2.02, r"$c/2L$", ha="center", fontsize=6)
    ax.set_xlabel(r"$\nu - \nu_0$ (u.a.)")
    ax.set_yticks([])
    ax.set_ylim(0, 2.2)
    save(fig, "dmo_modes_laser.png")


def verrouillage():
    t = np.linspace(-0.6, 2.6, 4000)  # in units of T = 2L/c
    fig, axs = plt.subplots(4, 1, figsize=(4.6, 3.8), sharex=True)
    for ax, N in zip(axs, (1, 2, 4, 6)):
        e = sum(np.exp(2j * np.pi * k * t) for k in range(N))
        ax.plot(t, np.abs(e) ** 2 / N**2, color=BLUE)
        ax.set_ylabel(f"$N = {N}$", rotation=0, ha="right", va="center")
        ax.set_yticks([])
        ax.set_ylim(0, 1.1)
    axs[-1].set_xlabel(r"$t / (2L/c)$")
    save(fig, "dmo_verrouillage.png")


def gaussien():
    w0, lam = 1.0, 632.8e-9 * 1e3  # mm
    zr = np.pi * w0**2 / lam
    z = np.linspace(-3 * zr, 3 * zr, 500)
    w = w0 * np.sqrt(1 + (z / zr) ** 2)
    fig, ax = plt.subplots(figsize=(4.6, 2.3))
    ax.fill_between(z / 1e3, -w, w, color=ORANGE, alpha=0.25, lw=0)
    ax.plot(z / 1e3, w, color=ORANGE)
    ax.plot(z / 1e3, -w, color=ORANGE)
    th = lam / (np.pi * w0)
    ax.plot(z / 1e3, th * z, color=GREY, ls="--", lw=0.6)
    ax.plot(z / 1e3, -th * z, color=GREY, ls="--", lw=0.6)
    ax.axvline(zr / 1e3, color=GREY, lw=0.4, ls=":")
    ax.text(zr / 1e3, -3.6, "$z_R$", fontsize=6, ha="center")
    ax.annotate("", (0, -w0), (0, w0),
                arrowprops=dict(arrowstyle="<->", lw=0.6))
    ax.text(0.15, 0.2, "$2w_0$", fontsize=6)
    ax.set_xlabel(r"$z$ (m)")
    ax.set_ylabel(r"$\pm w(z)$ (mm)")
    ax.set_ylim(-3.9, 3.9)
    ax.grid(lw=0.3)
    save(fig, "dmo_gaussien.png")


# --- TD : schéma du Michelson (OCT) -------------------------------------------

def michelson():
    fig, ax = plt.subplots(figsize=(3.6, 3.0))
    ax.plot([-2.2, 2.0], [0, 0], color=ORANGE, lw=1)
    ax.plot([0, 0], [-2.0, 2.0], color=ORANGE, lw=1)
    ax.plot([-0.45, 0.45], [-0.45, 0.45], color="k", lw=1.6)
    ax.add_patch(Rectangle((2.0, -0.6), 0.12, 1.2, color=GREY))
    ax.add_patch(Rectangle((-0.6, 2.0), 1.2, 0.12, color=PURPLE, alpha=0.5))
    ax.add_patch(Rectangle((-2.7, -0.3), 0.5, 0.6, color=BLUE))
    ax.add_patch(Rectangle((-0.3, -2.5), 0.6, 0.3, color="k"))
    _arrow(ax, (2.35, 0), (2.85, 0))
    _arrow(ax, (2.85, 0), (2.35, 0))
    ax.text(2.6, 0.15, "$v$", fontsize=7, ha="center")
    ax.text(2.25, -0.85, "$M_1$", fontsize=7)
    ax.text(0.7, 2.05, r"$z$", fontsize=7)
    ax.text(-2.75, 0.45, "$S$", fontsize=7)
    ax.text(0.4, -2.45, "$D$", fontsize=7)
    ax.text(0.45, 0.45, "$L_s$", fontsize=7)
    ax.text(1.0, 0.12, "$L_1$", fontsize=7, color=ORANGE)
    ax.text(0.1, 1.2, "$L_2$", fontsize=7, color=ORANGE)
    ax.set_xlim(-3.0, 3.1)
    ax.set_ylim(-2.7, 2.5)
    ax.set_aspect("equal")
    ax.axis("off")
    save(fig, "dmo_michelson.png")


# --- TD 1 : optique géométrique -----------------------------------------------

def td1_prisme():
    fig, ax = plt.subplots(figsize=(3.6, 1.5))
    h = 1.0
    L = h / np.tan(np.radians(30))
    ax.fill([0, 0, L], [0, h, 0], color="0.75", lw=0.8, ec="k")
    ax.plot([-1.3, 0], [0.62, 0.62], color="k", lw=0.8)
    _arrow(ax, (-1.3, 0.62), (-0.7, 0.62))
    ax.text(-1.3, 0.7, "$S$", fontsize=7)
    ax.text(0.05, 0.67, "$I$", fontsize=7)
    ax.add_patch(Rectangle((0, 0), 0.07, 0.07, fill=False, lw=0.5))
    ax.add_patch(Rectangle((0, 0.62), 0.07, -0.07, fill=False, lw=0.5))
    ax.text(L - 0.45, 0.04, r"$30^\circ$", fontsize=6)
    ax.text(0.5, 0.25, "$n$", fontsize=7)
    ax.set_xlim(-1.4, L + 0.1)
    ax.set_ylim(-0.1, 1.1)
    ax.set_aspect("equal")
    ax.axis("off")
    save(fig, "dmo_td1_prisme.png")


def _lens_blank(ax, xa, foc, conv=True):
    ax.axhline(0, color="k", lw=0.6)
    if conv:
        _arrow(ax, (0, -1.4), (0, 1.4))
        _arrow(ax, (0, 1.4), (0, -1.4))
    else:
        ax.plot([0, 0], [-1.4, 1.4], color="k", lw=0.8)
        for y, d in ((1.4, 1), (-1.4, -1)):
            ax.plot([-0.12, 0, 0.12], [y + 0.15 * d, y, y + 0.15 * d],
                    color="k", lw=0.8)
    _arrow(ax, (xa, 0), (xa, 0.7), color=BLUE)
    obj, img = ("F", "F'") if conv else ("F'", "F")
    for x, lab in ((-foc, obj), (foc, img)):
        ax.plot([x, x], [-0.06, 0.06], color="k", lw=0.6)
    ax.text(-foc - 0.1, -0.35, f"${obj}$", fontsize=6)
    ax.text(foc - 0.1, -0.35, f"${img}$", fontsize=6)
    ax.text(0.05, -0.35, "$O$", fontsize=6)
    dy = -0.65 if abs(xa + foc) < 1e-6 else -0.35
    ax.text(xa - 0.1, dy, "$A$", fontsize=6, color=BLUE)
    ax.text(xa - 0.1, 0.8, "$B$", fontsize=6, color=BLUE)
    _arrow(ax, (-3.8, 1.3), (-3.1, 1.3))
    ax.text(-3.55, 1.42, "$+$", fontsize=6)
    ax.set_xlim(-4, 6)
    ax.set_ylim(-1.6, 1.6)
    ax.set_aspect("equal")
    ax.axis("off")


def td1_lentilles():
    cases = [(-3.0, True, "(a)"), (-0.8, True, "(b)"), (-1.5, True, "(c)"),
             (-2.0, False, "(d)"), (-0.8, False, "(e)")]
    fig, axs = plt.subplots(5, 1, figsize=(4.2, 7.2))
    for ax, (xa, conv, lab) in zip(axs, cases):
        _lens_blank(ax, xa, 1.5, conv)
        ax.text(-4, -1.3, lab, fontsize=7)
    fig.tight_layout()
    save(fig, "dmo_td1_lentilles.png")


if __name__ == "__main__":
    corps_noir()
    refraction()
    lentille()
    polarisation()
    fresnel()
    young()
    n_fentes()
    coherence()
    spectre_cannele()
    diffraction()
    rayleigh()
    niveaux()
    modes_laser()
    verrouillage()
    gaussien()
    michelson()
    td1_prisme()
    td1_lentilles()
