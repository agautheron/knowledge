"""Figures of the Light Scattering course.

Run from the repository root with ``PYTHONPATH=.`` (uses ``style.py``).
"""
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

import style  # noqa: E402,F401

OUT = Path(__file__).resolve().parent


def fresnel_unpolarised(n1, n2, theta1):
    """Fresnel reflectance (unpolarised) from medium n1 to medium n2."""
    theta1 = np.asarray(theta1, dtype=float)
    s = n1 / n2 * np.sin(theta1)
    r = np.ones_like(theta1)
    ok = s < 1
    c1 = np.cos(theta1[ok])
    c2 = np.sqrt(1 - s[ok] ** 2)
    rs = (n1 * c1 - n2 * c2) / (n1 * c1 + n2 * c2)
    rp = (n1 * c2 - n2 * c1) / (n1 * c2 + n2 * c1)
    r[ok] = 0.5 * (rs**2 + rp**2)
    return r


def lambertian_reflectance(n1, n2, n=20001):
    """Reflectance of a Lambertian flux coming from medium n1: 2 int R mu dmu."""
    mu = np.linspace(0, 1, n)
    r = fresnel_unpolarised(n1, n2, np.arccos(mu))
    return np.trapezoid(2 * r * mu, mu)


def phase_functions():
    theta = np.linspace(0, 2 * np.pi, 721)
    c = np.cos(theta)
    fig = plt.figure(figsize=(5.0, 2.8))
    ax = fig.add_subplot(1, 1, 1, projection="polar")
    for g in (0.0, 0.5, 0.8, -0.5):
        p = (1 - g**2) / (1 + g**2 - 2 * g * c) ** 1.5
        ax.plot(theta, np.log10(p) + 2, label=f"HG, g = {g:+.1f}")
    ax.plot(theta, np.log10(0.75 * (1 + c**2)) + 2, "k--", label="Rayleigh")
    ax.set_rticks([1, 2, 3])
    ax.set_yticklabels(["0.1", "1", "10"])
    ax.set_rlim(0, 4.0)
    ax.set_title(r"$p(\cos\Theta)$ (log scale)", pad=12)
    ax.legend(loc="upper left", bbox_to_anchor=(1.05, 1.0), frameon=False)
    fig.tight_layout()
    fig.savefig(OUT / "ls_phase_functions.png", bbox_inches="tight")
    plt.close(fig)


def internal_reflections():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 2.6))
    th = np.radians(np.linspace(0, 90, 901))
    for n in (1.33, 1.5, 1.7):
        a1.plot(np.degrees(th), fresnel_unpolarised(n, 1.0, th), label=f"n = {n}")
    a1.set_xlabel(r"internal angle $\theta$ (°)")
    a1.set_ylabel(r"$R_{21}(\theta)$")
    a1.set_title("Fresnel reflectance, medium → air")
    a1.legend(frameon=False)
    a1.set_xlim(0, 90)
    a1.set_ylim(0, 1.05)

    ns = np.linspace(1.0, 2.0, 101)
    ri = [lambertian_reflectance(n, 1.0) for n in ns]
    rn = [fresnel_unpolarised(n, 1.0, np.array([0.0]))[0] for n in ns]
    a2.plot(ns, ri, label="Lambertian flux")
    a2.plot(ns, rn, label="collimated, normal incidence")
    i15 = np.argmin(abs(ns - 1.5))
    a2.plot([1.5, 1.5], [rn[i15], ri[i15]], "k:", lw=0.5)
    a2.annotate(f"{ri[i15]:.0%}", (1.5, ri[i15]), xytext=(4, -10),
                textcoords="offset points")
    a2.annotate(f"{rn[i15]:.0%}", (1.5, rn[i15]), xytext=(4, 2),
                textcoords="offset points")
    a2.set_xlabel("relative refractive index $n$")
    a2.set_ylabel("internal reflectance $r_i$")
    a2.set_title("Internal reflectance of the interface")
    a2.legend(frameon=False)
    a2.set_xlim(1, 2)
    a2.set_ylim(0, 1)
    fig.tight_layout()
    fig.savefig(OUT / "ls_internal_reflections.png")
    plt.close(fig)


def monte_carlo_pi():
    rng = np.random.default_rng(2023)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 2.8))
    x, y = rng.random((2, 2000))
    inside = x**2 + y**2 < 1
    a1.scatter(x[inside], y[inside], s=1, c="#1f77b4")
    a1.scatter(x[~inside], y[~inside], s=1, c="#d62728")
    t = np.linspace(0, np.pi / 2, 200)
    a1.plot(np.cos(t), np.sin(t), "k", lw=0.8)
    a1.set_aspect("equal")
    a1.set_xlim(0, 1)
    a1.set_ylim(0, 1)
    a1.set_title(rf"2000 points: $\pi \approx$ {4 * inside.mean():.3f}")

    N = np.logspace(1, 6, 26).astype(int)
    for k in range(5):
        est = [4 * np.mean(np.sum(rng.random((2, n)) ** 2, axis=0) < 1) for n in N]
        a2.semilogx(N, est, ".-", lw=0.5, color="0.5")
    a2.axhline(np.pi, color="k", lw=0.8)
    a2.semilogx(N, np.pi + 1.64 / np.sqrt(N), "--", color="#d62728", lw=0.8,
                label=r"$\pi \pm 1.64/\sqrt{N}$")
    a2.semilogx(N, np.pi - 1.64 / np.sqrt(N), "--", color="#d62728", lw=0.8)
    a2.set_ylim(2.6, 3.7)
    a2.set_xlabel("number of points $N$")
    a2.set_ylabel(r"estimate of $\pi$")
    a2.set_title("5 independent runs")
    a2.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(OUT / "ls_monte_carlo_pi.png")
    plt.close(fig)


if __name__ == "__main__":
    phase_functions()
    internal_reflections()
    monte_carlo_pi()
    print("r_i(1.5) =", lambertian_reflectance(1.5, 1.0))
