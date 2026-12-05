"""Figures des modes opératoires (calibration spectrale, puissance laser).

Lancer depuis la racine du dépôt avec ``PYTHONPATH=.`` (utilise ``style.py``).
Les étiquettes sont des symboles, pour servir aux versions française et
anglaise. Toutes les données sont simulées par les scripts du cours.
"""
import sys
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Circle  # noqa: E402

import style  # noqa: E402,F401

OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT.parent / "scripts"))
import calib_spectrale as cs  # noqa: E402
import puissance_laser as pl  # noqa: E402

BLUE, ORANGE, GREEN, PURPLE, RED, GREY = ("#1e3a8a", "#d95f02", "#1b9e77",
                                          "#7b3294", "#c0392b", "0.45")


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight", dpi=200)
    plt.close(fig)


def arrow(ax, p, q, color="k", lw=1.0, ms=9, style_="-|>"):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style_, mutation_scale=ms,
                                 color=color, lw=lw, shrinkA=0, shrinkB=0))


def box(ax, x, y, w, h, text, fc, fs=10):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06",
                                fc=fc, ec="k", lw=0.6))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs)


def blank(ax, xlim, ylim):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")


# --- Calibration spectrale ----------------------------------------------------

def montage_spectro():
    """Lampe Hg-Ar ou laser -> diffuseur -> fibre -> spectromètre -> PC."""
    fig, ax = plt.subplots(figsize=(8.0, 2.6))
    blank(ax, (0, 16), (-2.2, 2.2))
    box(ax, 0.2, 0.55, 2.0, 0.9, "Hg-Ar", "#fbe3c4")
    box(ax, 0.2, -1.45, 2.0, 0.9, "He-Ne", "#f8d7d3")
    ax.plot([3.4, 3.4], [-1.6, 1.6], color=GREY, lw=5, alpha=0.5)
    ax.text(3.4, 1.85, "OD", ha="center", fontsize=9, color=GREY)
    arrow(ax, (2.3, 1.0), (3.2, 0.25), color=ORANGE)
    arrow(ax, (2.3, -1.0), (3.2, -0.25), color=RED)
    t = np.linspace(0, 1, 50)
    ax.plot(3.7 + 4.3 * t, 0.35 * np.sin(2 * np.pi * t), color="k", lw=2)
    ax.text(5.9, 0.6, r"$\varnothing$ 50–200 µm", ha="center", fontsize=9)
    ax.add_patch(FancyBboxPatch((8.1, -1.2), 4.4, 2.4, boxstyle="round,pad=0.06",
                                fc="#e3e8f5", ec="k", lw=0.6))
    ax.plot([8.4, 8.4], [-0.3, 0.3], color="k", lw=2)            # fente
    ax.text(8.4, -0.6, r"$w$", ha="center", fontsize=9)
    arrow(ax, (8.5, 0), (10.6, 0.5), color=ORANGE, lw=0.8)
    ax.plot([10.7, 10.9], [0.9, 0.1], color="k", lw=2.5)          # réseau
    for k, c in enumerate((PURPLE, GREEN, RED)):
        arrow(ax, (10.85, 0.4), (12.0, -0.9 + 0.35 * k), color=c, lw=0.8)
    ax.plot([12.1, 12.1], [-1.0, 0.2], color="k", lw=4)           # barrette
    ax.text(12.35, -0.45, r"$p$", fontsize=10)
    arrow(ax, (12.7, 0), (13.6, 0))
    box(ax, 13.7, -0.45, 2.0, 0.9, r"$S(p)$", "#e5f4ec")
    ax.text(10.3, -1.75, r"$\lambda(p) = c_0 + c_1 p + c_2 p^2 + c_3 p^3$",
            ha="center", fontsize=10)
    save(fig, "mop_montage_spectro.png")


def spectre():
    lampe, noir, nominal, sat, ctrl, vrai = cs.simule()
    r = cs.analyse(lampe, noir, nominal, sat, ctrl)
    p = np.arange(lampe.size)
    lam = np.polyval(r["coef"][::-1], p)
    y = r["y"]
    fig, ax = plt.subplots(figsize=(8.0, 3.2))
    ax.semilogy(lam, np.maximum(y, 3), color=BLUE, lw=0.7)
    ok, pix = r["ok"], r["pix"]
    yp = y[np.round(pix).astype(int)]
    lp = np.polyval(r["coef"][::-1], pix)
    ax.plot(lp[ok], 1.6 * yp[ok], "v", color=GREEN, ms=5, label=r"$\checkmark$")
    ax.plot(lp[~ok], 1.6 * yp[~ok], "x", color=RED, ms=5, label=r"$\times$")
    for l0 in (404.656, 435.833, 546.074, 696.543, 763.511, 811.531, 912.297):
        k = np.argmin(abs(lp - l0))
        ax.text(l0, 3.5 * yp[k], f"{l0:.1f}", rotation=90, ha="center",
                va="bottom", fontsize=7)
    ax.axhline(10 * r["bruit"], color=GREY, ls="--", lw=0.8)
    ax.text(200, 12 * r["bruit"], r"$10\,\sigma$", color=GREY, fontsize=8)
    ax.set_xlabel(r"$\lambda$ (nm)")
    ax.set_ylabel(r"$S - S_{\rm dark}$ (DN)")
    ax.set_ylim(3, 5e5)
    ax.legend(loc="upper left", fontsize=8)
    save(fig, "mop_spectre_hgar.png")


def residus():
    lampe, noir, nominal, sat, ctrl, vrai = cs.simule()
    r = cs.analyse(lampe, noir, nominal, sat, ctrl)
    P, L = r["pix"][r["ok"]], r["lam"][r["ok"]]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.0, 3.2),
                                 gridspec_kw=dict(width_ratios=[2.2, 1]))
    for n, c in zip((1, 2, 3), (ORANGE, PURPLE, BLUE)):
        coef = np.polyfit(P, L, n)
        a1.plot(L, 1e3 * (L - np.polyval(coef, P)), "o-", color=c, ms=3,
                lw=0.7, label=f"$n = {n}$")
    a1.set_yscale("symlog", linthresh=50)
    a1.axhline(0, color="k", lw=0.5)
    a1.set_xlabel(r"$\lambda$ (nm)")
    a1.set_ylabel(r"$\lambda_{\rm NIST} - \lambda(p)$ (pm)")
    a1.legend(fontsize=8, ncol=3)
    deg = sorted(r["cv"])
    a2.semilogy(deg, [1e3 * r["cv"][d] for d in deg], "o-", color=BLUE)
    a2.axvline(r["degre"], color=GREEN, ls="--")
    a2.set_xticks(deg)
    a2.set_xlabel(r"$n$")
    a2.set_ylabel(r"$\mathrm{RMS}_{\rm CV}$ (pm)")
    fig.tight_layout()
    save(fig, "mop_residus.png")


def resolution():
    """Doublet Hg 576.96 / 579.07 nm à trois résolutions."""
    lam = np.linspace(572, 584, 1200)
    fig, ax = plt.subplots(figsize=(6.0, 3.0))
    for fw, c in zip((0.5, 1.5, 2.5), (BLUE, ORANGE, RED)):
        s = fw / 2.3548
        y = sum(a * np.exp(-0.5 * ((lam - l) / s) ** 2)
                for l, a in ((576.960, 1.0), (579.066, 1.1)))
        ax.plot(lam, y / y.max(), color=c, label=rf"$\delta\lambda = {fw}$ nm")
    for l in (576.960, 579.066):
        ax.axvline(l, color=GREY, lw=0.6, ls=":")
    ax.set_xlabel(r"$\lambda$ (nm)")
    ax.set_ylabel(r"$S / S_{\max}$")
    ax.legend(fontsize=8)
    save(fig, "mop_resolution.png")


# --- Puissance laser ------------------------------------------------------------

def montage_laser():
    fig, ax = plt.subplots(figsize=(8.0, 2.3))
    blank(ax, (0, 16), (-1.6, 1.8))
    box(ax, 0.2, -0.5, 2.2, 1.0, r"$x \to I$", "#e3e8f5")
    box(ax, 2.8, -0.5, 2.0, 1.0, "LD", "#f8d7d3")
    arrow(ax, (2.4, 0), (2.8, 0))
    ax.plot([4.9, 11.0], [0, 0], color=RED, lw=2)
    ax.plot([7.0, 7.0], [-1.1, -0.25], color="k", lw=2)
    ax.plot([7.0, 7.0], [0.25, 1.1], color="k", lw=2)
    ax.text(7.0, 1.3, r"$\varnothing_{\rm iris}$", ha="center", fontsize=9)
    ax.add_patch(Circle((11.6, 0), 0.6, fc="#fbe3c4", ec="k", lw=0.6))
    ax.text(11.6, -1.0, r"$\varnothing_{\rm capteur}$", ha="center", fontsize=9)
    ax.plot([12.2, 13.2], [0, 0], color="k", lw=1)
    box(ax, 13.2, -0.5, 2.6, 1.0, r"$P,\ \lambda_{\rm set}$", "#e5f4ec")
    ax.text(9.0, 0.3, r"$\theta \approx 0$", fontsize=9)
    save(fig, "mop_montage_laser.png")


def courbe_pi():
    bal, sta = pl.simule()
    consigne, sens, P = bal.T
    g = pl.moyennes(consigne, sens, P)
    x, Pu, su, n = g[+1]
    xd, Pd, _, _ = g[-1]
    eta, xth, a, res = pl.ajuste_seuil(x, Pu)
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.5, 4.6), sharex=True,
                                 gridspec_kw=dict(height_ratios=[2.2, 1]))
    a1.errorbar(x, Pu, 2 * su, fmt="o", color=BLUE, ms=3, label=r"$\uparrow$")
    a1.plot(xd, Pd, "s", mfc="none", color=ORANGE, ms=5, label=r"$\downarrow$")
    xx = np.linspace(xth, x.max(), 50)
    a1.plot(xx, eta * (xx - xth), color=GREY, ls="--",
            label=r"$\eta\,(x - x_{th})$")
    a1.axhspan(0.1 * Pu.max(), 0.5 * Pu.max(), color=GREEN, alpha=0.1)
    a1.axvline(xth, color=GREY, lw=0.6)
    a1.text(xth + 1, 0.85 * Pu.max(), r"$x_{th}$", color="k")
    a1.set_ylabel(r"$P$ (mW)")
    a1.legend(fontsize=8, loc="lower right")
    a2.plot(x[a], 100 * res / Pu.max(), "o-", color=BLUE, ms=3)
    a2.axhline(0, color="k", lw=0.5)
    a2.set_xlabel(r"$x$ (mA)")
    a2.set_ylabel(r"$\Delta P / P_{\max}$ (%)")
    fig.tight_layout()
    save(fig, "mop_courbe_pi.png")


def stabilite():
    rng = np.random.default_rng(5)
    t = np.arange(0, 5400, 1.0)
    chauffe = 1 - 0.03 * np.exp(-t / 400)
    P = 50 * chauffe * (1 + 0.004 * t / 3600) * (1 + 0.002 * rng.standard_normal(t.size)) \
        + 0.05 * np.cumsum(rng.standard_normal(t.size)) / 60
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.0, 3.0))
    a1.plot(t / 60, P, color=BLUE, lw=0.4)
    a1.axvspan(0, 30, color=GREY, alpha=0.15)
    a1.text(15, P.min(), r"$t_{\rm chauffe}$", ha="center", va="bottom", fontsize=9)
    a1.set_xlabel(r"$t$ (min)")
    a1.set_ylabel(r"$P$ (mW)")
    y = P[t >= 1800]
    tau = np.unique(np.logspace(0, np.log10(len(y) / 4), 25).astype(int))
    ad = pl.allan(y, tau) / y.mean()
    a2.loglog(tau, 100 * ad, "o-", color=BLUE, ms=3)
    a2.loglog(tau, 100 * ad[0] / np.sqrt(tau), color=GREY, ls="--", lw=0.8)
    a2.text(tau[3], 100 * ad[0] / np.sqrt(tau[3]) * 0.6, r"$\tau^{-1/2}$",
            color=GREY, fontsize=9)
    a2.set_xlabel(r"$\tau$ (s)")
    a2.set_ylabel(r"$\sigma_A(\tau)/\bar P$ (%)")
    fig.tight_layout()
    save(fig, "mop_stabilite.png")


if __name__ == "__main__":
    montage_spectro()
    spectre()
    residus()
    resolution()
    montage_laser()
    courbe_pi()
    stabilite()
