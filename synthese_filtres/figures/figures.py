"""Figures of the Digital Filter Design course.

Run from the repository root with ``PYTHONPATH=.`` (uses ``style.py``).
Labels use symbols or proper names only, so that the same images serve the
French and English versions of the site.
"""
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from scipy import signal  # noqa: E402

import style  # noqa: E402,F401

OUT = Path(__file__).resolve().parent
NFFT = 8192
COLORS = ["#1f6f9f", "#d95f02", "#7b3294", "#1b9e77", "#a50f15"]


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight", dpi=200)
    plt.close(fig)


def spectrum_db(h):
    H = np.fft.rfft(h, NFFT)
    f = np.fft.rfftfreq(NFFT)
    return f, 20 * np.log10(np.abs(H) / np.abs(H).max() + 1e-12)


def fenetres():
    M = 31
    wins = [("boxcar", "rect"), ("hann", "Hann"),
            ("blackmanharris", "Blackman-Harris"), (("kaiser", 4), "Kaiser")]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.2, 2.4))
    for (w, name), c in zip(wins, COLORS):
        win = signal.get_window(w, M, fftbins=False)
        ax1.plot(np.arange(M), win, color=c, label=name)
        f, db = spectrum_db(win)
        ax2.plot(f, db, color=c, lw=0.7)
    ax1.set_xlabel(r"$n$")
    ax1.set_title(r"$w[n]$")
    ax1.legend(fontsize=5)
    ax2.set_xlabel(r"$f$")
    ax2.set_title(r"$|W(f)|$ (dB)")
    ax2.set_ylim(-100, 3)
    ax2.set_xlim(0, 0.5)
    for ax in (ax1, ax2):
        ax.grid(lw=0.3)
    fig.tight_layout()
    save(fig, "sf_fenetres.png")


def passe_bas_fenetre():
    fc = 0.15
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.2, 2.4))
    for M, c in zip((31, 61, 101), COLORS):
        h = signal.firwin(M, 2 * fc, window="boxcar")
        H = np.abs(np.fft.rfft(h, NFFT))
        ax1.plot(np.fft.rfftfreq(NFFT), H, color=c, lw=0.8, label=rf"$M={M}$")
    ax1.set_title(r"$|H(f)|$")
    ax1.legend()
    for (w, name), c in zip([("boxcar", "rect"), ("hann", "Hann"),
                             ("blackman", "Blackman")], COLORS):
        h = signal.firwin(31, 2 * fc, window=w)
        f, db = spectrum_db(h)
        ax2.plot(f, db, color=c, lw=0.8, label=name)
    ax2.set_title(r"$|H(f)|$ (dB), $M = 31$")
    ax2.set_ylim(-100, 5)
    ax2.legend()
    for ax in (ax1, ax2):
        ax.set_xlabel(r"$f$")
        ax.set_xlim(0, 0.5)
        ax.axvline(fc, color="0.5", ls="--", lw=0.5)
        ax.grid(lw=0.3)
    fig.tight_layout()
    save(fig, "sf_passe_bas_fenetre.png")


def remez():
    fp, fa, M = 0.20, 0.26, 32
    h = signal.remez(M, [0, fp, fa, 0.5], [1, 0], fs=1)
    f = np.fft.rfftfreq(NFFT)
    H = np.abs(np.fft.rfft(h, NFFT))
    fig, (ax0, ax1, ax2) = plt.subplots(1, 3, figsize=(6.5, 2.2))
    ax0.stem(np.arange(M), h, linefmt=COLORS[0], markerfmt="o", basefmt=" ")
    ax0.set_title(r"$h[n]$")
    ax0.set_xlabel(r"$n$")
    ax1.plot(f, H, color=COLORS[0])
    ax1.set_title(r"$|H(f)|$")
    ax2.plot(f, 20 * np.log10(H + 1e-12), color=COLORS[0])
    ax2.set_title(r"$|H(f)|$ (dB)")
    ax2.set_ylim(-80, 5)
    for ax in (ax1, ax2):
        ax.set_xlabel(r"$f$")
        ax.set_xlim(0, 0.5)
        ax.axvspan(fp, fa, color="0.85", lw=0)
    for ax in (ax0, ax1, ax2):
        ax.grid(lw=0.3)
    fig.tight_layout()
    save(fig, "sf_remez.png")


def familles():
    N, wc = 5, 1.0
    w = np.logspace(-1, 1, 1000)
    designs = [
        ("Butterworth", signal.butter(N, wc, analog=True)),
        ("Chebyshev I", signal.cheby1(N, 1, wc, analog=True)),
        ("Chebyshev II", signal.cheby2(N, 40, wc * 1.3, analog=True)),
        ("Cauer", signal.ellip(N, 1, 40, wc, analog=True)),
        ("Bessel", signal.bessel(N, wc, analog=True, norm="mag")),
    ]
    fig, ax = plt.subplots(figsize=(4.8, 2.6))
    for (name, (b, a)), c in zip(designs, COLORS):
        _, H = signal.freqs(b, a, w)
        ax.semilogx(w, 20 * np.log10(np.abs(H) + 1e-12), color=c, label=name)
    ax.set_xlabel(r"$\nu / \nu_c$")
    ax.set_ylabel(r"$|H(\nu)|$ (dB)")
    ax.set_ylim(-70, 5)
    ax.legend()
    ax.grid(lw=0.3, which="both")
    save(fig, "sf_familles.png")


def bilineaire():
    fp, fa, dp, da = 0.1, 0.15, 1, 15
    T = 1
    nu = np.linspace(0, 3, 500)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.2, 2.5))
    ax1.plot(nu, np.arctan(np.pi * nu * T) / np.pi, color=COLORS[0])
    ax1.plot(nu, nu * T, color="0.5", ls="--", lw=0.6)
    ax1.set_xlabel(r"$\nu T$")
    ax1.set_ylabel(r"$f$")
    ax1.set_ylim(0, 0.55)
    ax1.axhline(0.5, color="k", lw=0.4)
    N, wn = signal.buttord(2 * fp, 2 * fa, dp, da)
    b, a = signal.butter(N, wn)
    w, H = signal.freqz(b, a, worN=4096)
    f = w / (2 * np.pi)
    ax2.plot(f, 20 * np.log10(np.abs(H) + 1e-12), color=COLORS[0],
             label=rf"$N = {N}$")
    ax2.fill_between([0, fp], [-60, -60], [-dp, -dp], color="0.85", lw=0)
    ax2.fill_between([fa, 0.5], [-da, -da], [5, 5], color="0.85", lw=0)
    ax2.set_xlabel(r"$f$")
    ax2.set_ylabel(r"$|H(f)|$ (dB)")
    ax2.set_xlim(0, 0.5)
    ax2.set_ylim(-60, 3)
    ax2.legend()
    for ax in (ax1, ax2):
        ax.grid(lw=0.3)
    fig.tight_layout()
    save(fig, "sf_bilineaire.png")


if __name__ == "__main__":
    fenetres()
    passe_bas_fenetre()
    remez()
    familles()
    bilineaire()
