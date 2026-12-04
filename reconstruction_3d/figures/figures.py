"""Figures of the 3D Reconstruction course.

Run from the repository root with ``PYTHONPATH=.`` (uses ``style.py``).
Labels are symbols only, so that the same images serve the French and
English versions of the site.
"""
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

import style  # noqa: E402,F401

OUT = Path(__file__).resolve().parent
BLUE = "#1f6f9f"
ORANGE = "#d95f02"
GREY = "0.55"


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight", dpi=200)
    plt.close(fig)


def ransac():
    rng = np.random.default_rng(4)
    x = rng.uniform(0, 10, 40)
    y = 0.5 * x + 1 + 0.25 * rng.standard_normal(40)
    xo = rng.uniform(0, 10, 15)
    yo = rng.uniform(0, 10, 15)
    X = np.r_[x, xo]
    Y = np.r_[y, yo]
    a_ls, b_ls = np.polyfit(X, Y, 1)
    best, tol = None, 0.6
    for _ in range(200):
        i, j = rng.choice(X.size, 2, replace=False)
        if X[i] == X[j]:
            continue
        a = (Y[j] - Y[i]) / (X[j] - X[i])
        b = Y[i] - a * X[i]
        d = np.abs(a * X - Y + b) / np.hypot(a, 1)
        inl = d < tol
        if best is None or inl.sum() > best.sum():
            best = inl
    a_r, b_r = np.polyfit(X[best], Y[best], 1)
    xs = np.array([0, 10])
    fig, axes = plt.subplots(1, 2, figsize=(6, 2.5), sharey=True)
    axes[0].plot(X, Y, "o", color=GREY, ms=3)
    axes[0].plot(xs, a_ls * xs + b_ls, color=ORANGE)
    axes[0].set_title("LS")
    axes[1].plot(X[~best], Y[~best], "o", color=GREY, ms=3)
    axes[1].plot(X[best], Y[best], "o", color=BLUE, ms=3)
    axes[1].plot(xs, a_r * xs + b_r, color=BLUE)
    axes[1].fill_between(xs, a_r * xs + b_r - tol, a_r * xs + b_r + tol,
                         color=BLUE, alpha=0.12, lw=0)
    axes[1].set_title("RANSAC")
    for ax in axes:
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_xlabel(r"$x$")
    axes[0].set_ylabel(r"$y$", rotation=0)
    fig.tight_layout()
    save(fig, "r3d_ransac.png")


def stereo_rectifiee():
    B, f, Z = 4.0, 1.2, 6.0
    P = np.array([1.2, Z])
    cg, cd = np.array([0.0, 0.0]), np.array([B, 0.0])
    fig, ax = plt.subplots(figsize=(4.8, 3.2))
    for c in (cg, cd):
        ax.plot([c[0] - 1.2, c[0] + 1.2], [f, f], color="k", lw=1.2)
        ax.plot(*c, "ko", ms=4)
        ax.plot([c[0], c[0]], [0, Z + 0.4], color=GREY, ls=":", lw=0.7)
    ax.plot(*P, "o", color=ORANGE)
    for c in (cg, cd):
        ax.plot([c[0], P[0]], [c[1], P[1]], color=ORANGE, lw=0.8)
    xg = cg[0] + (P[0] - cg[0]) * f / Z
    xd = cd[0] + (P[0] - cd[0]) * f / Z
    ax.plot([xg, xd], [f, f], "o", color=BLUE, ms=4)
    ax.annotate("", xy=(cd[0], -0.6), xytext=(cg[0], -0.6),
                arrowprops=dict(arrowstyle="<->", lw=0.6))
    ax.text(B / 2, -0.7, r"$B$", ha="center", va="top")
    ax.annotate("", xy=(-1.6, f), xytext=(-1.6, 0),
                arrowprops=dict(arrowstyle="<->", lw=0.6))
    ax.text(-1.7, f / 2, r"$f$", ha="right", va="center")
    ax.annotate("", xy=(5.8, Z), xytext=(5.8, 0),
                arrowprops=dict(arrowstyle="<->", lw=0.6))
    ax.text(5.9, Z / 2, r"$Z$", ha="left", va="center")
    ax.text(*(P + [0.15, 0.1]), r"$P$", color=ORANGE)
    ax.text(xg - 0.1, f + 0.15, r"$x$", color=BLUE, ha="right")
    ax.text(xd + 0.1, f + 0.15, r"$x'$", color=BLUE)
    ax.text(cg[0], -0.15, r"$C$", ha="center", va="top")
    ax.text(cd[0], -0.15, r"$C'$", ha="center", va="top")
    ax.set_xlim(-2.2, 6.4)
    ax.set_ylim(-1.3, Z + 0.6)
    ax.set_aspect("equal")
    ax.axis("off")
    save(fig, "r3d_stereo_rectifiee.png")


if __name__ == "__main__":
    ransac()
    stereo_rectifiee()
