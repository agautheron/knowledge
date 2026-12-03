"""Spectres des sujets d'examen de TP (traitement du signal).

Module de la TFD de signaux de N = 40 points échantillonnés à 1000 Hz.
Lancer : ``python spectres.py`` (depuis la racine du dépôt, avec style.py
dans le PYTHONPATH) ; les images sont écrites à côté du script.
"""
import os
import numpy as np
import matplotlib.pyplot as plt
import style  # noqa: F401

here = os.path.dirname(os.path.abspath(__file__))
FE, N = 1000, 40
f = np.arange(N) * FE / N


def raies(paires):
    """Spectre nul sauf aux fréquences données : {fréquence: hauteur}."""
    s = np.zeros(N)
    for fr, h in paires.items():
        s[int(round(fr * N / FE))] = h
    return s


def passe_bas(n_haut):
    """Porte fréquentielle : 1 sur les n_haut premiers points et leurs symétriques."""
    s = np.zeros(N)
    s[:n_haut] = 1
    s[N - n_haut + 1:] = 1
    return s


def trace(ax, s, ylabel, marker="o"):
    ax.plot(f, s, "--", color="0.35", lw=0.7)
    ax.plot(f, s, marker, mfc="none", color="k", ms=3)
    ax.set_xlim(0, FE)
    ax.set_xlabel("$f$ (Hz)")
    ax.set_ylabel(ylabel)
    ax.grid(True, ls=":", lw=0.4)


sujets = {
    1: (raies({200: 40, 300: 20, 700: 20, 800: 40}), passe_bas(10)),
    2: (raies({50: 20, 400: 40, 600: 40, 950: 20}), passe_bas(6)),
}
for k, (s1, s2) in sujets.items():
    fig, ax = plt.subplots(figsize=(3.0, 2.0), layout="constrained")
    trace(ax, s1, "$|S_1(f)|$")
    ax.set_ylim(0, 42)
    fig.savefig(os.path.join(here, f"examen{k}_s1.png"))
    plt.close(fig)

    fig, (a2, a3) = plt.subplots(1, 2, figsize=(5.6, 2.0), layout="constrained")
    trace(a2, s2, "$|S_2(f)|$", marker="d")
    a2.set_ylim(0, 1.05)
    a3.set_xlim(0, FE)
    a3.set_ylim(0, 42)
    a3.set_xlabel("$f$ (Hz)")
    a3.set_ylabel("$|S_3(f)|$")
    a3.grid(True, ls=":", lw=0.4)
    fig.savefig(os.path.join(here, f"examen{k}_s2_s3.png"))
    plt.close(fig)
print("ok")
