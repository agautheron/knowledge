"""Figures of the Geometric Feature Detection course.

Run from the repository root with ``PYTHONPATH=.`` (uses ``style.py``).
Only numpy and scipy are used: edge detection and the Hough transform are
implemented here in a few lines. Labels are symbols only, so that the same
images serve the French and English versions of the site.
"""
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from scipy import ndimage  # noqa: E402

import style  # noqa: E402,F401

OUT = Path(__file__).resolve().parent
TEAL = "#1b9aaa"
ORANGE = "#d95f02"
YELLOW = "#e6a700"
PURPLE = "#7b3294"


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight", dpi=200)
    plt.close(fig)


def house(n=200):
    """Synthetic grey-level image: a house with a door and a window."""
    img = np.zeros((n, n))
    yy, xx = np.mgrid[:n, :n]
    img[(xx > 50) & (xx < 150) & (yy > 95) & (yy < 170)] = 1.0
    roof = (yy > 40) & (yy <= 95) & (np.abs(xx - 100) < (yy - 40) * 1.1)
    img[roof] = 0.7
    img[(xx > 90) & (xx < 112) & (yy > 130) & (yy < 170)] = 0.3
    img[(xx > 62) & (xx < 82) & (yy > 108) & (yy < 125)] = 0.3
    return img


def gradient(img):
    ix = ndimage.sobel(img, axis=1)
    iy = ndimage.sobel(img, axis=0)
    return ix, iy, np.hypot(ix, iy)


def nms(g, ix, iy):
    """Keep only local maxima along the (quantised) gradient direction."""
    ang = (np.rad2deg(np.arctan2(iy, ix)) + 180) % 180
    q = (np.round(ang / 45) % 4).astype(int)
    offsets = [(0, 1), (1, 1), (1, 0), (1, -1)]
    out = np.zeros_like(g)
    for k, (di, dj) in enumerate(offsets):
        a = np.roll(g, (di, dj), axis=(0, 1))
        b = np.roll(g, (-di, -dj), axis=(0, 1))
        m = (q == k) & (g >= a) & (g >= b)
        out[m] = g[m]
    return out


def hysteresis(g, low, high):
    weak = g > low
    lab, _ = ndimage.label(weak, structure=np.ones((3, 3)))
    keep = np.unique(lab[g > high])
    return np.isin(lab, keep[keep > 0])


def canny_steps():
    rng = np.random.default_rng(0)
    img = house() + 0.15 * rng.standard_normal((200, 200))
    smooth = ndimage.gaussian_filter(img, 2)
    ix, iy, g = gradient(smooth)
    g /= g.max()
    thin = nms(g, ix, iy)
    edges = hysteresis(thin, 0.08, 0.2)
    panels = [(img, r"$I$"), (g, r"$G$"), (thin, "NMS"),
              (edges, r"$s_{low},\ s_{high}$")]
    fig, axes = plt.subplots(1, 4, figsize=(7, 2))
    for ax, (im, title) in zip(axes, panels):
        cmap = "gray" if im is img else "gray_r"
        ax.imshow(im, cmap=cmap)
        ax.set_title(title)
        ax.axis("off")
    fig.tight_layout()
    save(fig, "dc_canny.png")
    return edges


def hough_lines(edges, n_theta=180):
    h, w = edges.shape
    rho_max = int(np.ceil(np.hypot(h - 1, w - 1)))
    thetas = np.linspace(0, np.pi, n_theta, endpoint=False)
    acc = np.zeros((2 * rho_max + 1, n_theta))
    ys, xs = np.nonzero(edges)
    for j, t in enumerate(thetas):
        r = np.round(xs * np.cos(t) + ys * np.sin(t)).astype(int) + rho_max
        np.add.at(acc[:, j], r, 1)
    return acc, thetas, rho_max


def hough_principe():
    pts = [(-2.0, 2.5), (1.0, 1.2), (2.2, 0.68)]
    cols = [TEAL, ORANGE, YELLOW]
    th = np.linspace(0, np.pi, 300)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6, 2.4))
    xs = np.linspace(-3, 3, 10)
    a, b = np.polyfit([p[0] for p in pts[1:]], [p[1] for p in pts[1:]], 1)
    for (x, y), c in zip(pts, cols):
        a1.plot(x, y, "o", color=c)
        a2.plot(th, x * np.cos(th) + y * np.sin(th), color=c)
    a1.plot(xs, a * xs + b, "k", lw=0.8)
    t0 = np.arctan2(1, -a)
    r0 = b * np.sin(t0)
    a2.plot(t0, r0, "ko")
    for ax in (a1, a2):
        ax.axhline(0, color="k", lw=0.5)
        ax.axvline(0, color="k", lw=0.5)
        ax.set_xticks([])
        ax.set_yticks([])
    a1.set_xlabel(r"$x$")
    a1.set_ylabel(r"$y$", rotation=0)
    a1.set_xlim(-3, 3)
    a1.set_ylim(-0.5, 3.5)
    a2.set_xlabel(r"$\theta$")
    a2.set_ylabel(r"$\rho$", rotation=0)
    a2.set_xticks([0, np.pi / 2, np.pi])
    a2.set_xticklabels(["0", r"$\pi/2$", r"$\pi$"])
    a2.set_title(r"$\rho = x_i\cos\theta + y_i\sin\theta$", fontsize=8)
    fig.tight_layout()
    save(fig, "dc_hough_principe.png")


def hough_exemple(edges):
    acc, thetas, rho_max = hough_lines(edges)
    loc = (acc == ndimage.maximum_filter(acc, size=15)) & (acc > 35)
    peaks = np.argwhere(loc)
    fig, axes = plt.subplots(1, 3, figsize=(7, 2.3),
                             gridspec_kw=dict(width_ratios=[1, 1.4, 1]))
    axes[0].imshow(edges, cmap="gray_r")
    axes[0].axis("off")
    axes[1].imshow(np.sqrt(acc), aspect="auto", cmap="viridis",
                   extent=[0, np.pi, rho_max, -rho_max])
    axes[1].plot(thetas[peaks[:, 1]], peaks[:, 0] - rho_max, "s",
                 mfc="none", mec="r", ms=5)
    axes[1].set_xlabel(r"$\theta$")
    axes[1].set_ylabel(r"$\rho$")
    axes[1].set_title(r"$H(\theta, \rho)$")
    axes[2].imshow(edges, cmap="gray_r", alpha=0.4)
    h, w = edges.shape
    x = np.array([0, w - 1])
    for r, j in peaks:
        rho, t = r - rho_max, thetas[j]
        if abs(np.sin(t)) > 1e-3:
            axes[2].plot(x, (rho - x * np.cos(t)) / np.sin(t), "b", lw=0.8)
        else:
            axes[2].axvline(rho, color="b", lw=0.8)
    axes[2].set_xlim(0, w - 1)
    axes[2].set_ylim(h - 1, 0)
    axes[2].axis("off")
    fig.tight_layout()
    save(fig, "dc_hough_exemple.png")


def hough_cercles():
    r = 1.0
    pts = [(0.3, 1.0), (-0.6, 0.4), (0.9, 0.0)]
    cx, cy = 0.2, 0.0
    pts = [(cx + r * np.cos(a), cy + r * np.sin(a)) for a in (1.2, 2.6, 5.0)]
    cols = [TEAL, ORANGE, YELLOW]
    t = np.linspace(0, 2 * np.pi, 200)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6, 2.6))
    a1.plot(cx + r * np.cos(t), cy + r * np.sin(t), color="0.6", lw=0.8)
    for (x, y), c in zip(pts, cols):
        a1.plot(x, y, "o", color=c)
        a2.plot(x + r * np.cos(t), y + r * np.sin(t), color=c)
    a2.plot(cx, cy, "ko")
    for ax, (lx, ly) in zip((a1, a2), ((r"$x$", r"$y$"), (r"$a$", r"$b$"))):
        ax.set_aspect("equal")
        ax.set_xlim(-2.2, 2.4)
        ax.set_ylim(-2.2, 2.2)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_xlabel(lx)
        ax.set_ylabel(ly, rotation=0)
    fig.tight_layout()
    save(fig, "dc_hough_cercles.png")


if __name__ == "__main__":
    edges = canny_steps()
    hough_principe()
    hough_exemple(edges)
    hough_cercles()
