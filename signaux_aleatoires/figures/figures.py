"""Figures of the Random Signals course.

Run from the repository root with ``PYTHONPATH=.`` (uses ``style.py``).
Labels use mathematical symbols only, so that the same images serve the
French and English versions of the site.
"""
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from scipy import signal, stats  # noqa: E402

import style  # noqa: E402,F401

OUT = Path(__file__).resolve().parent
RNG = np.random.default_rng(1)

ORANGE = "#d95f02"
PURPLE = "#7b3294"
BLUE = "#1f6f9f"
GREY = "0.6"


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight", dpi=200)
    plt.close(fig)


def morphologie():
    t = np.linspace(0, 1, 1000)
    x = np.sin(2 * np.pi * 2 * t) + 0.4 * np.sin(2 * np.pi * 5 * t)
    k = np.linspace(0, 1, 26)
    xk = np.sin(2 * np.pi * 2 * k) + 0.4 * np.sin(2 * np.pi * 5 * k)
    q = 0.4
    fig, axes = plt.subplots(2, 2, figsize=(5.5, 3.2), sharex=True, sharey=True)
    axes[0, 0].plot(t, x, color=BLUE)
    axes[0, 0].set_title(r"$x(t)$")
    axes[0, 1].stem(k, xk, linefmt=BLUE, markerfmt="o", basefmt=" ")
    axes[0, 1].set_title(r"$x[k]$")
    axes[1, 0].plot(t, q * np.round(x / q), color=ORANGE)
    axes[1, 0].set_title(r"$x_q(t)$")
    axes[1, 1].stem(k, q * np.round(xk / q), linefmt=ORANGE, markerfmt="o",
                    basefmt=" ")
    axes[1, 1].set_title(r"$x_q[k]$")
    for ax in axes.flat:
        ax.axhline(0, color="k", lw=0.4)
        ax.set_yticks(q * np.arange(-3, 4))
        ax.set_yticklabels([])
        ax.grid(axis="y", lw=0.3)
    for ax in axes[1]:
        ax.set_xlabel(r"$t$")
    fig.tight_layout()
    save(fig, "sa_morphologie.png")


def realisations(name, kind):
    """Several realisations of a random process and the empirical mean."""
    t = np.linspace(0, 1, 500)
    K = 200
    if kind == "bruit":
        x = np.sin(2 * np.pi * 3 * t) + 0.5 * RNG.standard_normal((K, t.size))
        color = ORANGE
    else:
        phi = RNG.uniform(0, 2 * np.pi, K)
        x = np.sin(2 * np.pi * 3 * t + phi[:, None])
        color = "#e6a700"
    i0 = 90
    fig = plt.figure(figsize=(5.5, 3.6))
    gs = fig.add_gridspec(5, 2, width_ratios=[4, 1], hspace=0.15, wspace=0.08)
    for k in range(4):
        ax = fig.add_subplot(gs[k, 0])
        ax.plot(t, x[k], color=color, lw=0.7)
        ax.axvline(t[i0], color=PURPLE, ls="--", lw=0.6)
        ax.plot(t[i0], x[k, i0], "o", color=PURPLE)
        ax.set_ylabel(rf"$x_{k + 1}(t)$", rotation=0, ha="right", va="center")
        ax.set_xticks([])
        ax.set_yticks([])
    ax = fig.add_subplot(gs[4, 0])
    ax.plot(t, x[:30].T, color=color, lw=0.3, alpha=0.3)
    ax.plot(t, x.mean(0), color="k", lw=1)
    ax.axvline(t[i0], color=PURPLE, ls="--", lw=0.6)
    ax.set_ylabel(r"$\hat{m}_X(t)$", rotation=0, ha="right", va="center")
    ax.set_yticks([])
    ax.set_xticks([t[i0]])
    ax.set_xticklabels([r"$t_0$"])
    axh = fig.add_subplot(gs[:, 1])
    axh.hist(x[:, i0], bins=20, orientation="horizontal", density=True,
             color=PURPLE, alpha=0.7)
    axh.set_title(r"$f_{X(t_0)}$")
    axh.set_xticks([])
    axh.set_yticks([])
    save(fig, name)


def gaussienne():
    x = np.linspace(-4, 4, 801)
    f = stats.norm.pdf(x)
    fig, ax = plt.subplots(figsize=(4.5, 2.4))
    ax.plot(x, f, color=BLUE)
    for n, a in zip((3, 2, 1), (0.15, 0.25, 0.4)):
        m = np.abs(x) <= n
        ax.fill_between(x[m], f[m], color=BLUE, alpha=a, lw=0)
    for n, p in zip((1, 2, 3), ("0.683", "0.954", "0.997")):
        ax.annotate("", xy=(-n, 0.42 + 0.04 * n), xytext=(n, 0.42 + 0.04 * n),
                    arrowprops=dict(arrowstyle="<->", lw=0.5))
        ax.text(0, 0.425 + 0.04 * n, p, ha="center", va="bottom", fontsize=6)
    ax.set_xticks(range(-3, 4))
    ax.set_xticklabels([r"$m-3\sigma$", r"$m-2\sigma$", r"$m-\sigma$", r"$m$",
                        r"$m+\sigma$", r"$m+2\sigma$", r"$m+3\sigma$"])
    ax.set_yticks([])
    ax.set_ylim(0, 0.58)
    ax.spines[["top", "right", "left"]].set_visible(False)
    save(fig, "sa_gaussienne.png")


def colored_noise(alpha, n, rng):
    """Noise whose PSD is proportional to 1/nu^alpha (spectral shaping)."""
    w = rng.standard_normal(n)
    W = np.fft.rfft(w)
    nu = np.fft.rfftfreq(n)
    nu[0] = nu[1]
    x = np.fft.irfft(W / nu ** (alpha / 2), n)
    return x / x.std()


def bruits_colores():
    n = 2**14
    rng = np.random.default_rng(3)
    cases = [(-2, PURPLE), (-1, BLUE), (0, GREY), (1, "#e7839b"),
             (2, "#a50f15")]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6, 2.6))
    for i, (a, c) in enumerate(cases):
        x = colored_noise(a, n, rng)
        seg = x[:400] - x[:400].mean()
        ax1.plot(seg / seg.std() - 5 * i, color=c, lw=0.5)
        f, p = signal.welch(x, nperseg=1024)
        ax2.loglog(f[1:], p[1:], color=c, lw=0.8, label=rf"$\alpha = {a}$")
    ax1.set_xticks([])
    ax1.set_yticks([])
    ax1.set_xlabel(r"$t$")
    ax2.set_xlabel(r"$f$")
    ax2.set_ylabel(r"$\hat{\Gamma}(f)$")
    ax2.legend(loc="lower left", ncols=2)
    fig.tight_layout()
    save(fig, "sa_bruits_colores.png")


def biais_variance():
    x = np.linspace(-4, 5, 600)
    fig, ax = plt.subplots(figsize=(4.5, 2.2))
    ax.plot(x, stats.norm.pdf(x, -1.3, 0.45), color=BLUE,
            label=r"$\hat{\theta}_1$")
    ax.plot(x, stats.norm.pdf(x, 0.0, 1.4), color=PURPLE,
            label=r"$\hat{\theta}_2$")
    ax.axvline(-1.3, color=BLUE, ls="--", lw=0.6)
    ax.axvline(0.0, color="k", lw=0.6)
    ax.set_xticks([-1.3, 0])
    ax.set_xticklabels([r"$\mathbb{E}(\hat{\theta}_1)$",
                        r"$\theta = \mathbb{E}(\hat{\theta}_2)$"])
    ax.set_yticks([])
    ax.legend()
    ax.spines[["top", "right", "left"]].set_visible(False)
    save(fig, "sa_biais_variance.png")


def estimateurs_dsp():
    n = 8192
    rng = np.random.default_rng(5)
    b, a = signal.butter(4, 0.2)
    x = signal.lfilter(b, a, rng.standard_normal(n))
    w, h = signal.freqz(b, a, worN=2048)
    f_th = w / (2 * np.pi)
    th = 10 * np.log10(np.abs(h) ** 2 + 1e-12)
    M = 256
    ests = [
        ("periodogram", signal.periodogram(x, window="boxcar")),
        ("Bartlett", signal.welch(x, window="boxcar", nperseg=M, noverlap=0)),
        ("Welch", signal.welch(x, window="hann", nperseg=M, noverlap=M // 2)),
    ]
    titles = [r"$\hat{\Gamma}_1$", r"$\hat{\Gamma}_2$", r"$\hat{\Gamma}_3$"]
    fig, axes = plt.subplots(1, 3, figsize=(6.5, 2.2), sharey=True)
    for ax, (_, (f, p)), title in zip(axes, ests, titles):
        ax.plot(f[1:], 10 * np.log10(p[1:] / 2), color=BLUE, lw=0.5)
        ax.plot(f_th, th, color="k", lw=0.8, ls="--")
        ax.set_title(title)
        ax.set_xlabel(r"$f$")
        ax.set_ylim(-90, 15)
        ax.grid(lw=0.3)
    axes[0].set_ylabel("dB")
    fig.tight_layout()
    save(fig, "sa_estimateurs_dsp.png")


def filtre_adapte():
    fs = 1000
    t = np.arange(0, 0.5, 1 / fs)
    tm = np.arange(0, 0.08, 1 / fs)
    motif = np.sin(2 * np.pi * 60 * tm) * np.hanning(tm.size)
    s = np.zeros_like(t)
    for start in (0.12, 0.32):
        i = int(start * fs)
        s[i:i + tm.size] += motif
    rng = np.random.default_rng(7)
    x = s + 0.8 * rng.standard_normal(t.size)
    y = np.convolve(x, motif[::-1], mode="same") / np.sum(motif**2)
    env = np.abs(signal.hilbert(y))
    env = np.convolve(env, np.ones(15) / 15, mode="same")
    seuil = 0.5
    fig, axes = plt.subplots(3, 1, figsize=(5.5, 3.4), sharex=True)
    axes[0].plot(t, s, color=PURPLE, lw=0.8)
    axes[0].set_ylabel(r"$s(t)$", rotation=0, ha="right", va="center")
    axes[1].plot(t, x, color=ORANGE, lw=0.5)
    axes[1].set_ylabel(r"$x(t)$", rotation=0, ha="right", va="center")
    axes[2].plot(t, y, color=PURPLE, lw=0.6)
    axes[2].plot(t, (env > seuil).astype(float), color="k", lw=1)
    axes[2].axhline(seuil, color=GREY, ls="--", lw=0.6)
    axes[2].set_ylabel(r"$y(t)$", rotation=0, ha="right", va="center")
    axes[2].set_xlabel(r"$t$ (s)")
    for ax in axes:
        ax.set_yticks([])
    fig.tight_layout()
    save(fig, "sa_filtre_adapte.png")


if __name__ == "__main__":
    morphologie()
    realisations("sa_realisations.png", "bruit")
    realisations("sa_phase_aleatoire.png", "phase")
    gaussienne()
    bruits_colores()
    biais_variance()
    estimateurs_dsp()
    filtre_adapte()
