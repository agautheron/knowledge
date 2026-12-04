"""Figures of the lecture notes on noise in optical acquisition systems.

Run from the repository root with ``PYTHONPATH=.`` (uses ``style.py``).
Labels use symbols only, so that the same images serve the French and
English versions of the site. All data are simulated.
"""
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import (Circle, FancyArrowPatch, FancyBboxPatch,  # noqa: E402
                                Polygon, Rectangle)
from scipy.stats import norm, poisson  # noqa: E402

import style  # noqa: E402,F401

OUT = Path(__file__).resolve().parent
BLUE, ORANGE, GREEN, PURPLE, RED, GREY = ("#1f6f9f", "#d95f02", "#1b9e77",
                                          "#7b3294", "#c0392b", "0.45")
RNG = np.random.default_rng(1288)


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight", dpi=200)
    plt.close(fig)


def arrow(ax, p, q, color="k", lw=1.0, ms=9):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=ms,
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


# --- Chapitre 1 : modèle -------------------------------------------------------

def modele():
    """Linear camera model (EMVA 1288): photons -> electrons -> DN."""
    fig, ax = plt.subplots(figsize=(8.0, 2.4))
    blank(ax, (0, 16.5), (-1.6, 2.3))
    box(ax, 0.2, -0.45, 2.2, 0.9, r"$\mu_p,\ \sigma_p^2 = \mu_p$", "#fbe3c4")
    box(ax, 3.4, -0.45, 1.4, 0.9, r"$\eta$", "#e5f4ec")
    box(ax, 7.6, -0.45, 1.4, 0.9, r"$K$", "#efe3f3")
    box(ax, 13.3, -0.45, 2.9, 0.9, r"$\mu_y,\ \sigma_y^2$", "#e3f0f8")
    arrow(ax, (2.5, 0), (3.3, 0))
    arrow(ax, (4.9, 0), (5.7, 0))
    ax.add_patch(Circle((6.15, 0), 0.4, fc="white", ec="k", lw=0.8))
    ax.text(6.15, 0, "+", ha="center", va="center", fontsize=12)
    arrow(ax, (6.6, 0), (7.5, 0))
    arrow(ax, (9.1, 0), (10.0, 0))
    ax.add_patch(Circle((10.45, 0), 0.4, fc="white", ec="k", lw=0.8))
    ax.text(10.45, 0, "+", ha="center", va="center", fontsize=12)
    arrow(ax, (10.9, 0), (11.6, 0))
    box(ax, 11.7, -0.45, 1.0, 0.9, r"$Q$", "#eeeeee")
    arrow(ax, (12.8, 0), (13.2, 0))
    arrow(ax, (6.15, 1.5), (6.15, 0.45), color=GREY)
    ax.text(6.15, 1.75, r"$\mu_d,\ \sigma_d^2$", ha="center", fontsize=10,
            color=GREY)
    arrow(ax, (10.45, 1.5), (10.45, 0.45), color=GREY)
    ax.text(10.45, 1.75, r"$\sigma_{ADC}^2$", ha="center", fontsize=10, color=GREY)
    ax.text(12.2, 0.75, r"$\sigma_q^2 = \dfrac{1}{12}$", ha="center", fontsize=9,
            color=GREY)
    ax.text(5.2, 0.3, r"$\mu_e$", fontsize=9, color=GREEN)
    for x, s in ((1.3, "1"), (4.1, "2"), (6.15, "3"), (8.3, "4"), (12.2, "5"),
                 (14.75, "6")):
        ax.text(x, -1.0, s, ha="center", fontsize=9, color=GREY)
    ax.text(8.25, -1.55, r"$\mu_y = K(\mu_d + \eta\,\mu_p),\qquad "
            r"\sigma_y^2 = K^2\sigma_d^2 + \sigma_q^2 + K(\mu_y - \mu_{y,d})$",
            ha="center", fontsize=10)
    save(fig, "bru_modele.png")


def poisson_fig():
    """Poisson distribution vs Gaussian approximation."""
    fig, axs = plt.subplots(1, 3, figsize=(7.5, 2.2))
    for ax, mu in zip(axs, (2, 10, 100)):
        k = np.arange(0, int(mu + 5 * np.sqrt(mu) + 4))
        ax.bar(k, poisson.pmf(k, mu), width=1.0, color=BLUE, alpha=0.5,
               edgecolor=BLUE, lw=0.3, label=r"$\mathcal{P}(\mu)$")
        x = np.linspace(k[0], k[-1], 400)
        ax.plot(x, norm.pdf(x, mu, np.sqrt(mu)), color=ORANGE,
                label=r"$\mathcal{N}(\mu, \mu)$")
        ax.set_title(rf"$\mu = {mu}$")
        ax.set_xlabel(r"$k$")
        ax.set_yticks([])
    axs[0].legend(frameon=False)
    fig.tight_layout()
    save(fig, "bru_poisson.png")


def temporel_spatial():
    """Temporal vs spatial (fixed-pattern) noise on simulated frames."""
    n, nf = 64, 100
    K, sig_d, mu_e = 0.5, 6.0, 400.0
    prnu = 1 + 0.02 * RNG.standard_normal((n, n))
    dsnu = (8 * RNG.standard_normal((1, n)) + 2 * RNG.standard_normal((n, n))
            + 30 * np.hypot(*np.meshgrid(np.linspace(-1, 1, n),
                                         np.linspace(-1, 1, n))))
    frames = np.empty((nf, n, n))
    for i in range(nf):
        e = RNG.poisson(mu_e * prnu) + dsnu + sig_d * RNG.standard_normal((n, n))
        frames[i] = K * (100 + e)
    fig, axs = plt.subplots(1, 3, figsize=(7.5, 2.6))
    data = (frames[0], frames.mean(0), frames.std(0, ddof=1))
    titles = (r"$y[m,n]$ (1)", r"$\langle y \rangle_t$ (2)",
              r"$\sigma_t(y)$ (3)")
    for ax, d, t in zip(axs, data, titles):
        im = ax.imshow(d, cmap="gray")
        ax.set_title(t)
        ax.set_xticks([])
        ax.set_yticks([])
        cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.03)
        cb.ax.tick_params(labelsize=5)
    fig.tight_layout()
    save(fig, "bru_temporel_spatial.png")


def snr():
    """SNR vs photons: read-noise, shot-noise and PRNU regimes."""
    fig, ax = plt.subplots(figsize=(4.8, 3.0))
    mup = np.logspace(0, 6.5, 400)
    eta, sd, prnu, sat = 0.6, 8.0, 0.01, 2.0e4
    mue = eta * mup
    snr_t = mue / np.sqrt(sd ** 2 + mue)
    snr_tot = mue / np.sqrt(sd ** 2 + mue + (prnu * mue) ** 2)
    m = mue <= sat
    ax.loglog(mup[m], snr_t[m], color="k", label=r"$\sigma_d,\ \sqrt{\mu_e}$")
    ax.loglog(mup[m], snr_tot[m], color=RED, ls="--",
              label=r"$+\ \mathrm{PRNU}$")
    ax.loglog(mup, np.sqrt(mup), color=GREY, lw=0.7, ls=":",
              label=r"$\sqrt{\mu_p}$")
    ax.axvline(sat / eta, color=GREY, lw=0.5)
    ax.text(sat / eta * 1.15, 0.3, r"$\mu_{e,sat}$", fontsize=7, color=GREY,
            rotation=90)
    ax.axvline(sd ** 2 / eta, color=BLUE, lw=0.5, ls=":")
    ax.axhline(1 / prnu, color=RED, lw=0.5, ls=":")
    ax.text(2, 1 / prnu * 1.2, r"$1/\mathrm{PRNU}$", fontsize=7, color=RED)
    ax.text(1.5, 0.05, "A", fontsize=10, color=BLUE)
    ax.text(300, 3, "B", fontsize=10, color=BLUE)
    ax.text(1.2e4, 18, "C", fontsize=10, color=BLUE)
    ax.set_xlabel(r"$\mu_p$ (photons)")
    ax.set_ylabel("SNR")
    ax.set_ylim(0.03, 3e3)
    ax.legend(frameon=False, loc="upper left")
    fig.tight_layout()
    save(fig, "bru_snr.png")


def quantification():
    """Quantization: staircase transfer and uniform error."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 2.4))
    x = np.linspace(0, 6, 600)
    a1.plot(x, x, color=GREY, ls="--", lw=0.7)
    a1.plot(x, np.round(x), color=BLUE)
    a1.set_xlabel(r"$x$ (DN)")
    a1.set_ylabel(r"$Q(x)$")
    a2.plot(x, np.round(x) - x, color=ORANGE)
    a2.axhline(0.5, color=GREY, lw=0.5, ls=":")
    a2.axhline(-0.5, color=GREY, lw=0.5, ls=":")
    a2.set_xlabel(r"$x$ (DN)")
    a2.set_ylabel(r"$Q(x) - x$")
    a2.text(3.2, 0.62, r"$\sigma_q^2 = \int_{-1/2}^{1/2} u^2\,\mathrm{d}u = 1/12$",
            fontsize=8)
    a2.set_ylim(-0.8, 0.95)
    fig.tight_layout()
    save(fig, "bru_quantification.png")


# --- Chapitre 2 : caméras ------------------------------------------------------

def simulate_camera(mu_p, K=0.42, eta=0.55, sig_d=7.0, mu_d=60.0, sat=4000,
                    prnu=0.008, n=128, bits=12, rng=RNG):
    """Two frames of a uniform illumination (mean mu_p photons/pixel)."""
    g = 1 + prnu * rng.standard_normal((n, n))
    frames = []
    for _ in range(2):
        e = rng.poisson(np.clip(eta * mu_p * g, 0, None)).astype(float)
        e = np.minimum(e, sat)
        y = K * (mu_d + e + sig_d * rng.standard_normal((n, n)))
        frames.append(np.clip(np.round(y), 0, 2 ** bits - 1))
    return frames


def ptc():
    """Photon transfer curve: variance vs mean, and log-log noise vs signal."""
    mup = np.r_[0, np.geomspace(5, 1.4e4, 40)]
    K = 0.42
    dark = simulate_camera(0)
    mu_dark = 0.5 * (dark[0].mean() + dark[1].mean())
    var_dark = 0.5 * np.var(dark[0] - dark[1])
    mu, var = [], []
    for p in mup:
        a, b = simulate_camera(p)
        mu.append(0.5 * (a.mean() + b.mean()) - mu_dark)
        var.append(0.5 * np.var(a - b) - var_dark)
    mu, var = np.array(mu), np.array(var)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.0, 2.7))
    a1.plot(mu, var, "o", ms=2.5, color=BLUE)
    lin = (mu > 0.05 * mu.max()) & (mu < 0.7 * mu.max())
    p = np.polyfit(mu[lin], var[lin], 1)
    xx = np.linspace(0, mu.max(), 10)
    a1.plot(xx, np.polyval(p, xx), color=ORANGE, lw=0.8,
            label=rf"$K = {p[0]:.3f}$ DN/e$^-$")
    a1.set_xlabel(r"$\mu_y - \mu_{y,d}$ (DN)")
    a1.set_ylabel(r"$\sigma_y^2 - \sigma_{y,d}^2$ (DN$^2$)")
    a1.legend(frameon=False)
    a1.text(0.55 * mu.max(), 0.15 * var.max(), r"$\mu_{e,sat}$", fontsize=8)
    # log-log PTC with the three regions
    s = np.geomspace(0.1, 5000, 300)  # signal in DN
    read = np.full_like(s, K * 7.0)
    shot = np.sqrt(K * s)
    fpn = 0.008 * s
    tot = np.sqrt(read ** 2 + shot ** 2 + fpn ** 2)
    a2.loglog(s, tot, color="k", label=r"$\sigma_{tot}$")
    a2.loglog(s, read, color=BLUE, ls="--", label=r"$K\sigma_d$")
    a2.loglog(s, shot, color=GREEN, ls="--", label=r"$\sqrt{K\mu}$")
    a2.loglog(s, fpn, color=RED, ls="--", label=r"$\mathrm{PRNU}\cdot\mu$")
    a2.set_ylim(0.3, 100)
    a2.set_xlabel(r"$\mu$ (DN)")
    a2.set_ylabel(r"$\sigma$ (DN)")
    a2.legend(frameon=False, fontsize=6, loc="upper left")
    for x, y, t in ((0.3, 1.6, "0"), (30, 2.3, "1/2"), (2000, 9, "1")):
        a2.text(x, y, t, fontsize=7, color=GREY)
    fig.tight_layout()
    save(fig, "bru_ptc.png")
    return p


def obscurite():
    """Dark signal vs exposure time and vs temperature."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.6, 2.5))
    t = np.linspace(0, 10, 30)
    for T, col in ((-10, BLUE), (10, GREEN), (30, ORANGE)):
        Id = 5 * 2 ** ((T - 20) / 6.5)
        y = 60 + Id * t + RNG.normal(0, 0.8, t.size)
        a1.plot(t, y, "o", ms=2, color=col)
        a1.plot(t, 60 + Id * t, color=col, lw=0.8, label=rf"$T = {T}$ °C")
    a1.set_xlabel(r"$t_{exp}$ (s)")
    a1.set_ylabel(r"$\mu_d$ (e$^-$)")
    a1.legend(frameon=False, fontsize=6)
    T = np.linspace(-40, 40, 200)
    a2.semilogy(T, 5 * 2 ** ((T - 20) / 6.5), color="k")
    a2.set_xlabel(r"$T$ (°C)")
    a2.set_ylabel(r"$\mu_I$ (e$^-$/s)")
    a2.text(-35, 30, r"$\mu_I \propto 2^{T/T_d}$", fontsize=8)
    a2.grid(lw=0.3, which="both")
    fig.tight_layout()
    save(fig, "bru_obscurite.png")


def scmos():
    """Per-pixel read noise distribution: CCD vs sCMOS (RTS tail)."""
    fig, ax = plt.subplots(figsize=(4.6, 2.5))
    ccd = RNG.normal(6.0, 0.15, 200000)
    sc = RNG.lognormal(np.log(1.3), 0.22, 200000)
    rts = RNG.random(200000) < 0.01
    sc[rts] *= RNG.uniform(2, 8, rts.sum())
    bins = np.linspace(0, 10, 300)
    ax.hist(sc, bins, color=ORANGE, alpha=0.6, label="sCMOS", log=True)
    ax.hist(ccd, bins, color=BLUE, alpha=0.6, label="CCD", log=True)
    ax.axvline(np.median(sc), color=ORANGE, lw=0.6, ls="--")
    ax.axvline(np.sqrt(np.mean(sc ** 2)), color=RED, lw=0.6, ls=":")
    ax.text(np.sqrt(np.mean(sc ** 2)) + 0.1, 3e3, r"$\overline{\sigma}_{rms}$", fontsize=6, color=RED)
    ax.text(np.median(sc) + 0.1, 2e4, r"$\tilde{\sigma}$", fontsize=6, color=ORANGE)
    ax.set_xlabel(r"$\sigma_d$ (e$^-$)")
    ax.set_ylabel(r"$N_{pix}$")
    ax.legend(frameon=False)
    fig.tight_layout()
    save(fig, "bru_scmos.png")


def spectre_spatial():
    """Spectrogram of spatial noise: white noise vs periodic row pattern."""
    n = 512
    img = RNG.normal(0, 1, (n, n))
    img += 0.6 * np.sin(2 * np.pi * 0.125 * np.arange(n))[None, :]
    img += 0.5 * RNG.normal(0, 1, (n, 1))  # row noise
    f = np.fft.rfftfreq(n)
    sp = np.mean(np.abs(np.fft.rfft(img - img.mean(1, keepdims=True), axis=1)) ** 2,
                 axis=0) / n
    spv = np.mean(np.abs(np.fft.rfft(img - img.mean(0, keepdims=True), axis=0)) ** 2,
                  axis=1) / n
    fig, ax = plt.subplots(figsize=(4.6, 2.4))
    ax.semilogy(f[1:], np.sqrt(sp[1:]), color=BLUE, lw=0.7, label=r"$\nu_x$")
    ax.semilogy(f[1:], np.sqrt(spv[1:]), color=ORANGE, lw=0.7, label=r"$\nu_y$")
    ax.set_xlabel(r"$\nu$ (cycles/pixel)")
    ax.set_ylabel(r"$\sqrt{S}$ (DN)")
    ax.legend(frameon=False)
    ax.set_xlim(0, 0.5)
    fig.tight_layout()
    save(fig, "bru_spectre_spatial.png")


# --- Chapitre 3 : photodiode ---------------------------------------------------

def tia_schema():
    """Photodiode with transimpedance amplifier and its noise sources."""
    fig, ax = plt.subplots(figsize=(5.4, 3.0))
    blank(ax, (-0.5, 9.5), (-1.6, 3.6))
    # photodiode (triangle + bar) between ground and inverting node
    ax.plot([1, 1], [-1.0, 0.2], color="k", lw=1)
    ax.add_patch(Polygon([[0.7, 0.2], [1.3, 0.2], [1.0, 0.7]], fc="white", ec="k"))
    ax.plot([0.7, 1.3], [0.7, 0.7], color="k", lw=1.2)
    ax.plot([1, 1], [0.7, 1.5], color="k", lw=1)
    for d in (0, 0.3):
        arrow(ax, (-0.3 + d, 1.3 + d), (0.55 + d, 0.6 + d), color=ORANGE, ms=6)
    ax.text(-0.4, 1.8, r"$h\nu$", color=ORANGE)
    ax.plot([0.7, 1.3], [-1.0, -1.0], color="k")
    ax.plot([0.8, 1.2], [-1.12, -1.12], color="k")
    ax.plot([0.9, 1.1], [-1.24, -1.24], color="k")
    ax.text(1.4, 0.3, r"$C_d$", fontsize=9)
    # wire to op-amp inverting input
    ax.plot([1, 4], [1.5, 1.5], color="k", lw=1)
    ax.add_patch(Polygon([[4, 0.6], [4, 2.0], [6, 1.3]], fc="white", ec="k"))
    ax.text(4.1, 1.5, "−", fontsize=11, va="center")
    ax.text(4.1, 0.95, "+", fontsize=10, va="center")
    ax.plot([3.4, 4.0], [0.95, 0.95], color="k")
    ax.plot([3.4, 3.4], [0.95, 0.5], color="k")
    ax.plot([3.2, 3.6], [0.5, 0.5], color="k")
    ax.plot([6, 8.5], [1.3, 1.3], color="k")
    ax.text(8.6, 1.3, r"$V_s$", va="center")
    # feedback R and C
    ax.plot([3.0, 3.0], [1.5, 3.2], color="k")
    ax.plot([7.0, 7.0], [1.3, 3.2], color="k")
    ax.plot([3.0, 4.3], [2.4, 2.4], color="k")
    ax.add_patch(Rectangle((4.3, 2.25), 1.2, 0.3, fc="white", ec="k"))
    ax.plot([5.5, 7.0], [2.4, 2.4], color="k")
    ax.text(4.9, 2.7, r"$R_f$", ha="center")
    ax.plot([3.0, 4.75], [3.2, 3.2], color="k")
    ax.plot([4.75, 4.75], [3.0, 3.4], color="k")
    ax.plot([5.0, 5.0], [3.0, 3.4], color="k")
    ax.plot([5.0, 7.0], [3.2, 3.2], color="k")
    ax.text(4.9, 3.45, r"$C_f$", ha="center")
    # noise sources annotations
    ax.text(1.6, -0.9, r"$i_{sh},\ i_{d}$", color=RED, fontsize=9)
    ax.text(4.0, -0.2, r"$e_n,\ i_n$", color=RED, fontsize=9)
    ax.text(5.6, 1.9, r"$i_{R_f}$", color=RED, fontsize=9)
    ax.text(0.2, -1.6, r"$V_s = -R_f\,i_{ph},\qquad i_{ph} = \mathcal{R}\,\Phi$",
            fontsize=9)
    save(fig, "bru_tia_schema.png")


def tia_psd():
    """Input-referred current noise density of a photodiode + TIA."""
    fig, ax = plt.subplots(figsize=(4.8, 2.9))
    f = np.logspace(0, 7, 500)
    q, kT = 1.602e-19, 1.381e-23 * 300
    Rf, Cd, en, i_n, Iph, fc = 1e6, 50e-12, 5e-9, 5e-15, 100e-9, 30.0
    shot = np.sqrt(2 * q * Iph) * np.ones_like(f)
    john = np.sqrt(4 * kT / Rf) * np.ones_like(f)
    curr = i_n * np.ones_like(f)
    envolt = en * np.sqrt(1 / Rf ** 2 + (2 * np.pi * f * Cd) ** 2)
    flick = shot * np.sqrt(fc / f)
    Cf = 1.0 / (2 * np.pi * Rf * 1.5e5)
    bw = 1 / np.sqrt(1 + (f * 2 * np.pi * Rf * Cf) ** 2)
    tot = np.sqrt(shot ** 2 + john ** 2 + curr ** 2 + envolt ** 2 + flick ** 2)
    for y, c, lab, ls in ((shot, GREEN, r"$\sqrt{2eI}$", "--"),
                          (john, BLUE, r"$\sqrt{4k_BT/R_f}$", "--"),
                          (envolt, PURPLE, r"$e_n\,|1/R_f + j\omega C_d|$", "--"),
                          (flick, ORANGE, r"$1/f$", "--"),
                          (tot, "k", r"total", "-")):
        ax.loglog(f, y * 1e12, color=c, ls=ls, label=lab)
    ax.loglog(f, tot * bw * 1e12, color=RED, lw=0.7, ls=":",
              label=r"$\times |H(f)|$")
    ax.set_xlabel(r"$f$ (Hz)")
    ax.set_ylabel(r"pA/$\sqrt{\mathrm{Hz}}$")
    ax.set_ylim(1e-3, 30)
    ax.legend(frameon=False, fontsize=6, loc="upper left", ncol=2)
    fig.tight_layout()
    save(fig, "bru_tia_psd.png")


def allan():
    """Allan deviation of a simulated photodiode signal."""
    n, dt = 2 ** 17, 1e-3
    x = RNG.normal(0, 1, n)
    # 1/f (pink) component
    X = np.fft.rfft(RNG.normal(0, 1, n))
    fr = np.fft.rfftfreq(n, dt)
    X[1:] /= np.sqrt(fr[1:])
    X[0] = 0
    pink = np.fft.irfft(X, n)
    pink *= 2e-4 / pink.std()
    drift = 1e-4 * np.arange(n) * dt
    sig = 1 + 0.01 * x + pink + drift
    taus = np.unique(np.round(np.geomspace(1, n // 8, 40)).astype(int))
    adev = []
    for m in taus:
        k = n // m
        a = sig[: k * m].reshape(k, m).mean(1)
        adev.append(np.sqrt(0.5 * np.mean(np.diff(a) ** 2)))
    fig, ax = plt.subplots(figsize=(4.6, 2.8))
    ax.loglog(taus * dt, adev, "o-", ms=2, color="k")
    t = taus * dt
    ax.loglog(t, 0.01 * np.sqrt(dt / t), color=BLUE, ls="--", lw=0.7,
              label=r"$\tau^{-1/2}$")
    ax.loglog(t, 1e-4 * t / np.sqrt(2), color=RED, ls="--", lw=0.7,
              label=r"$\tau^{+1}$")
    i = np.argmin(adev)
    ax.plot(t[i], adev[i], "o", color=ORANGE, ms=5)
    ax.text(t[i], adev[i] * 0.55, r"$\tau_{opt}$", color=ORANGE, fontsize=8,
            ha="center")
    ax.set_xlabel(r"$\tau$ (s)")
    ax.set_ylabel(r"$\sigma_A(\tau)$")
    ax.legend(frameon=False)
    fig.tight_layout()
    save(fig, "bru_allan.png")


# --- Chapitre 4 : détecteurs à gain --------------------------------------------

def gain():
    """SNR of CCD, EMCCD, ideal detector vs photon number."""
    fig, ax = plt.subplots(figsize=(4.8, 2.9))
    mup = np.logspace(-1, 4.5, 300)
    eta = 0.9
    s = eta * mup
    ideal = np.sqrt(mup)
    ccd = s / np.sqrt(s + 0.02 + 10.0 ** 2)
    em = s / np.sqrt(2 * (s + 0.02) + (50.0 / 1000) ** 2)
    pmt = 0.25 * mup / np.sqrt(1.3 * 0.25 * mup + 0.01)
    ax.loglog(mup, ideal, color=GREY, ls=":", label=r"$\sqrt{\mu_p}$")
    ax.loglog(mup, ccd, color=BLUE, label=r"$\sigma_r = 10\ e^-$")
    ax.loglog(mup, em, color=ORANGE, label=r"$F^2 = 2,\ G = 1000$")
    ax.loglog(mup, pmt, color=PURPLE, label=r"$\eta = 0.25,\ F^2 = 1.3$")
    ax.axvline(10.0 ** 2 / eta, color=GREY, lw=0.5, ls="--")
    ax.set_xlabel(r"$\mu_p$ (photons)")
    ax.set_ylabel("SNR")
    ax.set_ylim(1e-2, 300)
    ax.legend(frameon=False, fontsize=6)
    fig.tight_layout()
    save(fig, "bru_gain.png")


def comptage():
    """Dead-time saturation of photon counters."""
    fig, ax = plt.subplots(figsize=(4.6, 2.7))
    tau = 50e-9
    n = np.logspace(4, 9, 300)
    ax.loglog(n, n, color=GREY, ls=":", label=r"$m = n$")
    ax.loglog(n, n / (1 + n * tau), color=BLUE, label=r"$m = n/(1 + n\tau)$")
    ax.loglog(n, n * np.exp(-n * tau), color=ORANGE,
              label=r"$m = n\,e^{-n\tau}$")
    ax.axhline(1 / tau, color=GREY, lw=0.5, ls="--")
    ax.text(1.2e4, 1.3 / tau, r"$1/\tau$", fontsize=7)
    ax.set_ylim(1e4, 1e8)
    ax.set_xlabel(r"$n$ (s$^{-1}$)")
    ax.set_ylabel(r"$m$ (s$^{-1}$)")
    ax.legend(frameon=False, fontsize=7)
    fig.tight_layout()
    save(fig, "bru_comptage.png")


# --- Chapitre 5 : spectromètres ------------------------------------------------

def spectro():
    """Raw, dark and reference spectra; per-pixel SNR of a reflectance."""
    lam = np.linspace(400, 1000, 600)
    lamp = np.exp(-((lam - 650) / 200) ** 2)
    qe = np.clip(np.exp(-((lam - 600) / 230) ** 2), 0.05, None)
    K, sig_d, dark = 0.5, 10.0, 800.0
    full = 50000
    ref_e = full * 0.7 * lamp * qe
    sample_e = ref_e * (0.4 + 0.3 * np.exp(-((lam - 760) / 25) ** 2) -
                        0.25 * np.exp(-((lam - 560) / 30) ** 2))
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.0, 2.6))
    a1.plot(lam, K * (dark + ref_e), color=GREY, label=r"$S_{ref}$")
    a1.plot(lam, K * (dark + sample_e), color=BLUE, label=r"$S$")
    a1.plot(lam, K * dark * np.ones_like(lam), color="k", ls="--",
            label=r"$S_{d}$")
    a1.set_xlabel(r"$\lambda$ (nm)")
    a1.set_ylabel("DN")
    a1.legend(frameon=False, fontsize=6)
    for N, col in ((1, ORANGE), (16, GREEN)):
        var_r = (sample_e + 2 * sig_d ** 2) / sample_e ** 2 + \
            (ref_e + 2 * sig_d ** 2) / ref_e ** 2
        snr_R = np.sqrt(N) / np.sqrt(var_r)
        a2.semilogy(lam, snr_R, color=col, label=rf"$N = {N}$")
    a2.set_xlabel(r"$\lambda$ (nm)")
    a2.set_ylabel(r"$\mathrm{SNR}(R)$")
    a2.legend(frameon=False, fontsize=6)
    a2.grid(lw=0.3, which="both")
    fig.tight_layout()
    save(fig, "bru_spectro.png")


# --- Chapitre 6 : protocole ----------------------------------------------------

def montage():
    """Measurement set-up for an EMVA-like characterisation."""
    fig, ax = plt.subplots(figsize=(7.0, 2.6))
    blank(ax, (-0.4, 13.6), (-1.9, 2.5))
    ax.add_patch(Rectangle((-0.3, -1.5), 13.7, 3.8, fc="#f2f2f2", ec="k",
                           lw=1.2, ls="--"))
    box(ax, 0.3, -0.5, 1.5, 1.0, "LED", "#fbe3c4", fs=8)
    ax.text(1.05, -0.85, r"$\lambda_0,\ \Delta\lambda$", ha="center", fontsize=8)
    ax.add_patch(Rectangle((2.6, -1.0), 0.25, 2.0, fc="#dddddd", ec="k"))
    ax.text(2.72, 1.2, r"$D$", ha="center", fontsize=9)
    for y in np.linspace(-0.8, 0.8, 5):
        arrow(ax, (1.9, 0), (2.55, y * 0.9), color=ORANGE, lw=0.5, ms=5)
    ax.add_patch(Polygon([[2.85, -1.0], [2.85, 1.0], [10.5, 0.35], [10.5, -0.35]],
                         fc="#fff4dd", ec="none", zorder=0))
    ax.add_patch(Rectangle((10.5, -0.55), 0.25, 1.1, fc=BLUE, ec="k"))
    ax.add_patch(Rectangle((10.75, -0.8), 1.3, 1.6, fc="#cfd8e3", ec="k"))
    ax.text(11.4, 1.05, r"$A$", ha="center", fontsize=9)
    ax.annotate("", (2.85, -1.25), (10.5, -1.25),
                arrowprops=dict(arrowstyle="<->", lw=0.6))
    ax.text(6.7, -1.2, r"$d \gg D$", ha="center", va="bottom", fontsize=9)
    ax.text(6.7, 0.35, r"$f_\# = d/D$", ha="center", fontsize=9)
    ax.plot([12.6, 12.6], [-0.4, 0.4], color=PURPLE, lw=4)
    ax.text(12.6, 0.6, r"$E$", ha="center", color=PURPLE, fontsize=9)
    ax.text(12.6, -0.75, r"$\mathcal{R}_{ref}$", ha="center", color=PURPLE,
            fontsize=8)
    ax.text(6.7, 1.4, r"$\mu_p = \dfrac{A\,E\,t_{exp}\,\lambda_0}{hc}$",
            ha="center", fontsize=10)
    save(fig, "bru_montage.png")


if __name__ == "__main__":
    modele()
    poisson_fig()
    temporel_spatial()
    snr()
    quantification()
    print("K fit", ptc())
    obscurite()
    scmos()
    spectre_spatial()
    tia_schema()
    tia_psd()
    allan()
    gain()
    comptage()
    spectro()
    montage()
