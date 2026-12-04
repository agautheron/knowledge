"""Figures of the Optoelectronics course.

Run from the repository root with ``PYTHONPATH=.`` (uses ``style.py``).
Labels use symbols and material names only, so that the same images serve
the French and English versions of the site.
"""
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

import style  # noqa: E402,F401

OUT = Path(__file__).resolve().parent
HC = 1.23984  # eV.um


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight", dpi=200)
    plt.close(fig)


def gap_lambda():
    eg = np.linspace(1.2, 4.2, 400)
    fig, ax = plt.subplots(figsize=(4.2, 2.6))
    lam = 1000 * HC / eg
    ax.axhspan(380, 720, color="0.92", lw=0)
    ax.plot(eg, lam, color="#1f6f9f")
    materials = {"GaAs": 1.42, "AlGaAs": 1.9, "GaAsP": 2.0, "GaP": 2.26,
                 "InGaN": 2.7, "GaN": 3.4, "AlN": 6.0}
    for name, e in materials.items():
        if e > 4.2:
            continue
        ax.plot(e, 1000 * HC / e, "o", color="#d95f02")
        ax.annotate(name, (e, 1000 * HC / e), textcoords="offset points",
                    xytext=(4, 4), fontsize=6)
    ax.set_xlabel(r"$E_g$ (eV)")
    ax.set_ylabel(r"$\lambda$ (nm)")
    ax.grid(lw=0.3)
    save(fig, "oe_gap_lambda.png")


def sensibilite():
    lam = np.linspace(0.2, 1.4, 600)
    lam_g = HC / 1.12
    fig, ax = plt.subplots(figsize=(4.2, 2.6))
    for eta, c in zip((1.0, 0.8, 0.5), ("#1f6f9f", "#7b3294", "#1b9e77")):
        r = np.where(lam <= lam_g, eta * lam / HC, 0)
        ax.plot(lam, r, color=c, label=rf"$\eta = {eta}$")
    ax.axvline(lam_g, color="0.4", ls="--", lw=0.6)
    ax.text(lam_g + 0.01, 0.05, r"$\lambda_g$ (Si)", fontsize=6)
    ax.set_xlabel(r"$\lambda$ ($\mu$m)")
    ax.set_ylabel(r"$R(\lambda)$ (A/W)")
    ax.legend()
    ax.grid(lw=0.3)
    save(fig, "oe_sensibilite.png")


def spectre_solaire():
    kT = 8.617e-5 * 5900
    e = np.linspace(0.01, 4.5, 1000)
    p = e**3 / np.expm1(e / kT)
    p /= p.max()
    eg = 1.12
    fig, ax = plt.subplots(figsize=(4.6, 2.6))
    ax.plot(e, p, color="k", lw=0.8)
    below = e < eg
    ax.fill_between(e[below], p[below], color="#a50f15", alpha=0.35, lw=0)
    above = ~below
    useful = p[above] * eg / e[above]
    ax.fill_between(e[above], useful, color="#1f6f9f", alpha=0.5, lw=0)
    ax.fill_between(e[above], useful, p[above], color="#d95f02", alpha=0.35,
                    lw=0)
    ax.axvline(eg, color="0.3", ls="--", lw=0.6)
    ax.text(eg + 0.03, 1.02, r"$E_g$ (Si)", fontsize=6)
    ax.set_xlabel(r"$h\nu$ (eV)")
    ax.set_ylabel(r"$\mathrm{d}\varphi/\mathrm{d}E$ (a.u.)")
    ax.set_ylim(0, 1.12)
    ax.set_xlim(0, 4.5)
    ax.grid(lw=0.3)
    save(fig, "oe_spectre_solaire.png")


if __name__ == "__main__":
    gap_lambda()
    sensibilite()
    spectre_solaire()
