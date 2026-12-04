"""Figures of the "Radiométrie" lecture notes (M2).

Run from the repository root with ``PYTHONPATH=.`` (uses ``style.py``).
Labels use symbols only, so that the same images serve the French and
English versions of the site.
"""
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import (Arc, Circle, Ellipse, FancyArrowPatch,  # noqa: E402
                                FancyBboxPatch, Polygon, Rectangle, Wedge)

import style  # noqa: E402,F401

OUT = Path(__file__).resolve().parent
BLUE, ORANGE, GREEN, PURPLE, RED, GREY = ("#1f6f9f", "#d95f02", "#1b9e77",
                                          "#7b3294", "#c0392b", "0.45")
LIGHT = "#fdf1d6"

H, C, KB = 6.626e-34, 2.998e8, 1.381e-23


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight", dpi=200)
    plt.close(fig)


def arrow(ax, p, q, color="k", lw=1.0, ms=8, style="-|>", ls="-", z=3):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=ms,
                                 color=color, lw=lw, ls=ls, zorder=z,
                                 shrinkA=0, shrinkB=0))


def blank(ax, xlim, ylim):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")


def surface(ax, x0, x1, y, color=GREY, hatch=True):
    ax.plot([x0, x1], [y, y], color="k", lw=1.2)
    if hatch:
        for x in np.linspace(x0, x1, int((x1 - x0) / 0.12)):
            ax.plot([x, x - 0.08], [y, y - 0.1], color=color, lw=0.5)


def planck(lam, T):
    """Spectral radiance (W m^-2 sr^-1 m^-1)."""
    with np.errstate(over="ignore"):
        return 2 * H * C**2 / lam**5 / np.expm1(H * C / (lam * KB * T))


def v_lambda(lam_nm):
    """Analytic approximation of the CIE photopic curve."""
    x = lam_nm / 1000
    return 1.019 * np.exp(-285.4 * (x - 0.559) ** 2)


def v_prime(lam_nm):
    """Analytic approximation of the CIE scotopic curve."""
    x = lam_nm / 1000
    return 0.992 * np.exp(-321.9 * (x - 0.507) ** 2)


# --- Chapitre 1 : géométrie --------------------------------------------------

def angles():
    """Plane angle vs solid angle."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.0, 2.8))
    # plane angle
    blank(a1, (-0.3, 2.4), (-1.3, 1.3))
    t = np.linspace(-np.pi / 2, np.pi / 2, 200)
    a1.plot(2 * np.cos(t), 2 * np.sin(t), color=GREY, lw=0.6, ls="--")
    al = 0.45
    tt = np.linspace(-al, al, 50)
    a1.plot(2 * np.cos(tt), 2 * np.sin(tt), color=ORANGE, lw=2.5)
    for s in (-1, 1):
        a1.plot([0, 2 * np.cos(al)], [0, 2 * s * np.sin(al)], color="k", lw=0.8)
    a1.add_patch(Arc((0, 0), 0.9, 0.9, theta1=-np.degrees(al),
                     theta2=np.degrees(al), color=BLUE, lw=1))
    a1.text(0.55, 0.0, r"$\alpha$", color=BLUE, va="center", fontsize=10)
    a1.text(2.1, 0, r"$\ell$", color=ORANGE, va="center", fontsize=10)
    a1.text(0.9, -0.62, r"$r$", fontsize=9)
    a1.plot(0, 0, "ko", ms=3)
    a1.text(0.2, -1.2, r"$\alpha = \ell / r$   (rad)", fontsize=9)
    # solid angle
    blank(a2, (-0.3, 2.6), (-1.3, 1.3))
    a2.plot(2 * np.cos(t), 2 * np.sin(t), color=GREY, lw=0.6, ls="--")
    a2.add_patch(Ellipse((2 * np.cos(al), 0), 0.38, 2 * 2 * np.sin(al),
                         fc=ORANGE, ec=ORANGE, alpha=0.55))
    tt = np.linspace(-al, al, 50)
    a2.plot(2 * np.cos(tt), 2 * np.sin(tt), color=ORANGE, lw=1)
    for s in (-1, 1):
        a2.plot([0, 2 * np.cos(al)], [0, 2 * s * np.sin(al)], color="k", lw=0.8)
    a2.add_patch(Ellipse((0.65, 0), 0.12, 2 * 0.65 * np.tan(al) * 0.95,
                         fill=False, ec=BLUE, lw=0.8))
    a2.text(0.75, 0.32, r"$\Omega$", color=BLUE, fontsize=10)
    a2.text(2.15, 0.15, r"$A$", color=ORANGE, fontsize=10)
    a2.text(0.9, -0.62, r"$r$", fontsize=9)
    a2.plot(0, 0, "ko", ms=3)
    a2.text(0.2, -1.2, r"$\Omega = A / r^2$   (sr)", fontsize=9)
    fig.tight_layout()
    save(fig, "rad_angles.png")


def angle_solide_spherique():
    """Elementary solid angle in spherical coordinates (3D)."""
    fig = plt.figure(figsize=(4.2, 3.8))
    ax = fig.add_subplot(projection="3d")
    ax.view_init(elev=22, azim=28)
    u, v = np.meshgrid(np.linspace(0, np.pi / 2, 30), np.linspace(0, 2 * np.pi, 60))
    ax.plot_wireframe(np.sin(u) * np.cos(v), np.sin(u) * np.sin(v), np.cos(u),
                      color="0.82", lw=0.3)
    th0, dth, ph0, dph = 0.75, 0.22, 0.55, 0.35
    tt, pp = np.meshgrid(np.linspace(th0, th0 + dth, 10),
                         np.linspace(ph0, ph0 + dph, 10))
    ax.plot_surface(np.sin(tt) * np.cos(pp), np.sin(tt) * np.sin(pp), np.cos(tt),
                    color=ORANGE, alpha=0.9, shade=False)
    for L, lab in (([1.25, 0, 0], "x"), ([0, 1.25, 0], "y"), ([0, 0, 1.25], "z")):
        ax.quiver(0, 0, 0, *L, color="k", lw=0.8, arrow_length_ratio=0.06)
        ax.text(*(1.08 * np.array(L)), f"${lab}$")
    tc, pc = th0 + dth / 2, ph0 + dph / 2
    d = np.array([np.sin(tc) * np.cos(pc), np.sin(tc) * np.sin(pc), np.cos(tc)])
    ax.plot([0, d[0]], [0, d[1]], [0, d[2]], color=BLUE, lw=1.2)
    ax.text(*(1.12 * d), r"$\mathrm{d}\Omega$", color=ORANGE)
    s = np.linspace(0, tc, 30)
    ax.plot(0.35 * np.sin(s) * np.cos(pc), 0.35 * np.sin(s) * np.sin(pc),
            0.35 * np.cos(s), color=BLUE, lw=1)
    ax.text(0.12, 0.08, 0.42, r"$\theta$", color=BLUE)
    ax.plot([0, np.cos(pc)], [0, np.sin(pc)], [0, 0], color=GREY, ls="--", lw=0.7)
    s = np.linspace(0, pc, 30)
    ax.plot(0.4 * np.cos(s), 0.4 * np.sin(s), 0 * s, color=GREEN, lw=1)
    ax.text(0.45 * np.cos(pc / 2), 0.45 * np.sin(pc / 2), -0.08, r"$\varphi$",
            color=GREEN)
    ax.plot([d[0], d[0]], [d[1], d[1]], [0, d[2]], color=GREY, ls=":", lw=0.7)
    ax.set_xlim(-0.2, 1.1)
    ax.set_ylim(-0.2, 1.1)
    ax.set_zlim(0, 1.2)
    ax.set_box_aspect((1, 1, 0.95))
    ax.axis("off")
    ax.text2D(0.02, 0.02, r"$\mathrm{d}\Omega = \sin\theta\,\mathrm{d}\theta"
              r"\,\mathrm{d}\varphi$", transform=ax.transAxes, fontsize=10)
    save(fig, "rad_angle_solide_spherique.png")


def cone():
    """Solid angle and projected solid angle of a cone."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.2, 2.6),
                                 gridspec_kw={"width_ratios": [1, 1.3]})
    blank(a1, (-0.2, 2.3), (-1.2, 1.2))
    th = np.radians(32)
    a1.add_patch(Polygon([[0, 0], [2 * np.cos(th), 2 * np.sin(th)],
                          [2 * np.cos(th), -2 * np.sin(th)]], fc=LIGHT, ec="k", lw=0.7))
    a1.add_patch(Ellipse((2 * np.cos(th), 0), 0.35, 4 * np.sin(th), fc=ORANGE,
                         alpha=0.5, ec=ORANGE))
    a1.plot([0, 2.2], [0, 0], color=GREY, ls="-.", lw=0.6)
    a1.add_patch(Arc((0, 0), 1.3, 1.3, theta1=0, theta2=32, color=BLUE))
    a1.text(0.72, 0.12, r"$\theta_0$", color=BLUE, fontsize=10)
    a1.plot(0, 0, "ko", ms=3)
    t = np.linspace(0, np.pi / 2, 300)
    a2.plot(np.degrees(t), 2 * np.pi * (1 - np.cos(t)), color=BLUE,
            label=r"$\Omega = 2\pi(1-\cos\theta_0)$")
    a2.plot(np.degrees(t), np.pi * np.sin(t) ** 2, color=ORANGE,
            label=r"$\Omega_p = \pi\sin^2\theta_0$")
    a2.plot(np.degrees(t), np.pi * t ** 2, color=GREY, ls="--", lw=0.8,
            label=r"$\pi\theta_0^2$")
    a2.axhline(2 * np.pi, color=BLUE, lw=0.5, ls=":")
    a2.axhline(np.pi, color=ORANGE, lw=0.5, ls=":")
    a2.set_ylim(0, 7)
    a2.set_xlim(0, 90)
    a2.set_xlabel(r"$\theta_0$ (°)")
    a2.set_ylabel("sr")
    a2.set_yticks([0, np.pi, 2 * np.pi])
    a2.set_yticklabels(["0", r"$\pi$", r"$2\pi$"])
    a2.legend(frameon=False, loc="upper left")
    fig.tight_layout()
    save(fig, "rad_cone.png")


def etendue():
    """Geometric étendue between two elementary surfaces."""
    fig, ax = plt.subplots(figsize=(5.0, 2.6))
    blank(ax, (-0.6, 5.4), (-1.2, 1.6))
    p1, p2 = np.array([0, 0]), np.array([4.5, 0.6])
    u = (p2 - p1) / np.linalg.norm(p2 - p1)
    for p, ang, col, lab in ((p1, 20, BLUE, "1"), (p2, 150, ORANGE, "2")):
        n = np.array([np.cos(np.radians(ang)), np.sin(np.radians(ang))])
        t = np.array([-n[1], n[0]])
        ax.plot(*np.array([p - 0.5 * t, p + 0.5 * t]).T, color=col, lw=3)
        arrow(ax, p, p + 0.9 * n, color=col)
        ax.text(*(p + 0.98 * n), rf"$\vec n_{lab}$", color=col, fontsize=9)
        ax.text(*(p - 0.75 * t + [0, -0.05]), rf"$\mathrm{{d}}S_{lab}$", color=col,
                fontsize=10, ha="center")
    ax.plot(*np.array([p1, p2]).T, color="k", lw=0.8)
    ax.text(2.3, 0.05, r"$d$", fontsize=10)
    # angles
    a = np.degrees(np.arctan2(u[1], u[0]))
    ax.add_patch(Arc(p1, 1.0, 1.0, theta1=a, theta2=20, color=BLUE))
    ax.text(0.58, 0.12, r"$\theta_1$", color=BLUE, fontsize=9)
    ax.add_patch(Arc(p2, 1.0, 1.0, theta1=150, theta2=a + 180, color=ORANGE))
    ax.text(3.75, 0.66, r"$\theta_2$", color=ORANGE, fontsize=9)
    # beam envelope
    for s in (-1, 1):
        n1 = np.array([np.cos(np.radians(20)), np.sin(np.radians(20))])
        n2 = np.array([np.cos(np.radians(150)), np.sin(np.radians(150))])
        t1 = np.array([-n1[1], n1[0]])
        t2 = np.array([-n2[1], n2[0]])
        ax.plot(*np.array([p1 + s * 0.5 * t1, p2 - s * 0.5 * t2]).T, color=GREY,
                lw=0.5, ls="--")
    ax.text(0.2, -1.1, r"$\mathrm{d}^2G = \dfrac{\mathrm{d}S_1\cos\theta_1\,"
            r"\mathrm{d}S_2\cos\theta_2}{d^2}$", fontsize=10)
    save(fig, "rad_etendue.png")


def etendue_optique():
    """Étendue through a lens: field x aperture (Lagrange invariant)."""
    fig, ax = plt.subplots(figsize=(6.2, 2.6))
    blank(ax, (-3.6, 4.6), (-1.6, 1.6))
    ax.plot([-3.8, 4.6], [0, 0], color=GREY, lw=0.5, ls="-.")
    # lens
    ax.add_patch(Ellipse((0, 0), 0.25, 2.6, fc="#d6eaf5", ec=BLUE, lw=0.8))
    so, si = -3.0, 3.6
    ho = 0.55
    hi = -ho * si / -so
    ax.plot([so, so], [0, ho], color=ORANGE, lw=3)
    ax.plot([si, si], [0, hi], color=ORANGE, lw=3)
    for yl in (1.3, -1.3, 0):
        ax.plot([so, 0, si], [ho, yl, hi], color=BLUE, lw=0.6)
        ax.plot([so, 0, si], [0, yl, 0], color=RED, lw=0.6)
    ax.add_patch(Arc((so, 0), 1.6, 1.6, theta1=0, theta2=np.degrees(np.arctan(1.3 / 3)),
                     color=RED))
    ax.text(so + 0.85, 0.1, r"$u$", color=RED, fontsize=10)
    ax.add_patch(Arc((si, 0), 1.6, 1.6, theta1=180 - np.degrees(np.arctan(1.3 / 3.6)),
                     theta2=180, color=RED))
    ax.text(si - 1.0, 0.1, r"$u'$", color=RED, fontsize=10)
    ax.text(so - 0.15, ho / 2, r"$h$", ha="right", color=ORANGE, fontsize=10)
    ax.text(si + 0.12, hi / 2, r"$h'$", ha="left", color=ORANGE, fontsize=10)
    ax.text(-0.2, 1.42, r"$D$", color=BLUE, fontsize=10)
    ax.text(so - 0.35, -0.3, r"$n$", fontsize=10)
    ax.text(si + 0.3, 0.25, r"$n'$", fontsize=10)
    ax.text(-3.4, -1.55, r"$n\,h\,\sin u = n'\,h'\,\sin u'$"
            r"$\quad\Rightarrow\quad n^2 G = n'^2 G'$", fontsize=10)
    save(fig, "rad_etendue_optique.png")


# --- Chapitre 2 : grandeurs ----------------------------------------------------

def grandeurs():
    """The five radiometric quantities at a glance."""
    fig, axs = plt.subplots(1, 4, figsize=(8.0, 2.4))
    labels = (r"$M = \dfrac{\mathrm{d}\Phi}{\mathrm{d}S}$",
              r"$E = \dfrac{\mathrm{d}\Phi}{\mathrm{d}S}$",
              r"$I = \dfrac{\mathrm{d}\Phi}{\mathrm{d}\Omega}$",
              r"$L = \dfrac{\mathrm{d}^2\Phi}{\mathrm{d}S\cos\theta\,"
              r"\mathrm{d}\Omega}$")
    for ax in axs:
        blank(ax, (-1.3, 1.3), (-1.0, 1.5))
    # exitance: arrows leaving a surface
    ax = axs[0]
    surface(ax, -0.8, 0.8, 0)
    ax.plot([-0.25, 0.25], [0, 0], color=ORANGE, lw=4)
    for a in np.radians(np.linspace(15, 165, 7)):
        arrow(ax, (0, 0.03), (1.0 * np.cos(a), 1.0 * np.sin(a)), color=ORANGE, lw=0.8)
    # irradiance: arrows arriving
    ax = axs[1]
    surface(ax, -0.8, 0.8, 0)
    ax.plot([-0.25, 0.25], [0, 0], color=BLUE, lw=4)
    for a in np.radians(np.linspace(25, 155, 6)):
        arrow(ax, (1.1 * np.cos(a), 1.1 * np.sin(a)), (0.2 * np.cos(a), 0.03),
              color=BLUE, lw=0.8)
    # intensity: point source and cone
    ax = axs[2]
    ax.plot(-0.9, 0.3, "o", color=ORANGE, ms=6)
    for a in np.radians(np.linspace(-150, 150, 11)):
        ax.plot([-0.9, -0.9 + 0.35 * np.cos(a)], [0.3, 0.3 + 0.35 * np.sin(a)],
                color=ORANGE, lw=0.5)
    th = np.radians(14)
    ax.add_patch(Polygon([[-0.9, 0.3], [1.1, 0.3 + 2 * np.tan(th)],
                          [1.1, 0.3 - 2 * np.tan(th)]], fc=LIGHT, ec="k", lw=0.6))
    ax.add_patch(Ellipse((1.1, 0.3), 0.15, 4 * np.tan(th), fc=ORANGE, alpha=0.5))
    ax.text(0.3, 0.42, r"$\mathrm{d}\Omega$", fontsize=9)
    # radiance: surface, oblique pencil
    ax = axs[3]
    surface(ax, -0.8, 0.8, 0)
    ax.plot([-0.25, 0.25], [0, 0], color=ORANGE, lw=4)
    arrow(ax, (0, 0), (0, 1.1), color=GREY, lw=0.6)
    th = np.radians(40)
    d = np.array([np.sin(th), np.cos(th)])
    tdir = np.array([d[1], -d[0]])
    tip = 1.3 * d
    ax.add_patch(Polygon([[-0.25, 0], [0.25, 0], tip + 0.28 * tdir,
                          tip - 0.28 * tdir], fc=LIGHT, ec="k", lw=0.5, zorder=1))
    arrow(ax, (0, 0), 1.25 * d, color=PURPLE, lw=1)
    ax.add_patch(Arc((0, 0), 0.8, 0.8, theta1=50, theta2=90, color=PURPLE))
    ax.text(0.06, 0.48, r"$\theta$", color=PURPLE, fontsize=9)
    for ax, lab in zip(axs, labels):
        ax.text(0, -0.75, lab, ha="center", fontsize=9)
    fig.tight_layout()
    save(fig, "rad_grandeurs.png")


def luminance():
    """Geometry of the radiance definition: projected area and solid angle."""
    fig, ax = plt.subplots(figsize=(5.0, 3.0))
    blank(ax, (-1.6, 3.4), (-0.6, 2.6))
    surface(ax, -1.5, 1.5, 0)
    ax.plot([-0.4, 0.4], [0, 0], color=ORANGE, lw=5)
    ax.text(0, -0.42, r"$\mathrm{d}S$", ha="center", color=ORANGE, fontsize=10)
    arrow(ax, (0, 0), (0, 2.1), color=GREY)
    ax.text(0.05, 2.15, r"$\vec n$", color=GREY, fontsize=10)
    th = np.radians(45)
    d = np.array([np.sin(th), np.cos(th)])
    tdir = np.array([d[1], -d[0]])
    # projected area
    a, b = np.array([-0.4, 0]), np.array([0.4, 0])
    pa, pb = (a @ tdir) * tdir, (b @ tdir) * tdir
    ax.plot(*np.array([pa, pb]).T, color=GREEN, lw=3)
    ax.plot(*np.array([a, pa]).T, color=GREEN, lw=0.5, ls=":")
    ax.plot(*np.array([b, pb]).T, color=GREEN, lw=0.5, ls=":")
    ax.text(*(pb + [0.08, -0.25]), r"$\mathrm{d}S\cos\theta$", color=GREEN,
            fontsize=9)
    # pencil
    tip = 2.6 * d
    ax.add_patch(Polygon([pa, pb, tip + 0.55 * tdir, tip - 0.55 * tdir],
                         fc=LIGHT, ec="k", lw=0.5, zorder=1))
    ax.add_patch(Ellipse(tip, 0.25, 1.1, angle=-45, fc=ORANGE, alpha=0.55))
    ax.text(*(tip + [0.25, 0.15]), r"$\mathrm{d}\Omega$", color=ORANGE, fontsize=10)
    arrow(ax, (0, 0), 2.0 * d, color=PURPLE, lw=1.2)
    ax.add_patch(Arc((0, 0), 1.2, 1.2, theta1=45, theta2=90, color=PURPLE))
    ax.text(0.15, 0.72, r"$\theta$", color=PURPLE, fontsize=10)
    ax.text(*(1.6 * d + [-0.55, 0.1]), r"$\mathrm{d}^2\Phi$", color=PURPLE,
            fontsize=10)
    save(fig, "rad_luminance.png")


def spectral():
    """Spectral radiance and band integration."""
    fig, ax = plt.subplots(figsize=(4.6, 2.4))
    lam = np.linspace(200, 3000, 600)
    L = planck(lam * 1e-9, 3000) * 1e-9
    ax.plot(lam, L, color="k")
    m = (lam >= 400) & (lam <= 700)
    ax.fill_between(lam[m], L[m], color=ORANGE, alpha=0.4)
    l0 = 1500
    i = np.argmin(abs(lam - l0))
    ax.add_patch(Rectangle((l0 - 30, 0), 60, L[i], color=BLUE))
    ax.annotate(r"$L_\lambda\,\mathrm{d}\lambda$", (l0, L[i] * 0.6), (1900, L[i] * 1.05),
                arrowprops=dict(arrowstyle="->", lw=0.6), color=BLUE)
    ax.text(420, L[m].max() * 1.05,
            r"$\int_{\lambda_1}^{\lambda_2} L_\lambda\,\mathrm{d}\lambda$", fontsize=8)
    ax.set_xlabel(r"$\lambda$ (nm)")
    ax.set_ylabel(r"$L_\lambda$ (W m$^{-2}$ sr$^{-1}$ nm$^{-1}$)")
    ax.set_xlim(200, 3000)
    ax.set_ylim(0)
    ax.text(2300, L.max() * 0.85, r"$T = 3000$ K", fontsize=7)
    fig.tight_layout()
    save(fig, "rad_spectral.png")


# --- Chapitre 3 : transferts ---------------------------------------------------

def conservation():
    """Conservation of radiance along a beam and at an interface."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.0, 2.6),
                                 gridspec_kw={"width_ratios": [1.2, 1]})
    blank(a1, (-0.4, 5.0), (-1.4, 1.6))
    a1.plot([0, 0], [-0.4, 0.4], color=BLUE, lw=3)
    a1.plot([4.2, 4.2], [-0.7, 0.7], color=ORANGE, lw=3)
    for y1 in (-0.4, 0.4):
        for y2 in (-0.7, 0.7):
            a1.plot([0, 4.2], [y1, y2], color=GREY, lw=0.4)
    a1.add_patch(Polygon([[0, -0.4], [0, 0.4], [4.2, 0.7], [4.2, -0.7]],
                         fc=LIGHT, ec="none", zorder=0))
    a1.text(0, -0.75, r"$\mathrm{d}S_1$", ha="center", color=BLUE, fontsize=10)
    a1.text(4.2, -1.05, r"$\mathrm{d}S_2$", ha="center", color=ORANGE, fontsize=10)
    a1.text(0, 0.6, r"$L_1$", ha="center", color=BLUE, fontsize=10)
    a1.text(4.2, 0.9, r"$L_2$", ha="center", color=ORANGE, fontsize=10)
    arrow(a1, (1.6, 0), (2.6, 0), color="k")
    a1.text(2.1, 0.12, r"$\mathrm{d}^2\Phi$", ha="center", fontsize=9)
    a1.text(2.1, -1.35, r"$\mathrm{d}^2\Phi = L_1\,\mathrm{d}^2G = L_2\,\mathrm{d}^2G"
            r"\ \Rightarrow\ L_1 = L_2$", ha="center", fontsize=9)
    # interface
    blank(a2, (-1.8, 1.8), (-1.6, 1.6))
    a2.add_patch(Rectangle((-1.8, -1.6), 3.6, 1.6, fc="#e3f0f8", ec="none"))
    a2.plot([-1.8, 1.8], [0, 0], color="k", lw=0.8)
    a2.plot([0, 0], [-1.5, 1.5], color=GREY, lw=0.5, ls="--")
    t1, t2 = np.radians(40), np.arcsin(np.sin(np.radians(40)) / 1.5)
    # incident cone (above) and refracted cone (below, narrower)
    for t, sgn, w in ((t1, 1, 0.22), (t2, -1, 0.15)):
        if sgn > 0:
            c = np.array([-1.5 * np.sin(t), 1.5 * np.cos(t)])
        else:
            c = np.array([1.5 * np.sin(t), -1.5 * np.cos(t)])
        perp = np.array([np.cos(t), np.sin(t)])
        a2.add_patch(Polygon([[0, 0], c + w * perp, c - w * perp], fc=LIGHT,
                             ec="k", lw=0.5))
    arrow(a2, (-1.2 * np.sin(t1), 1.2 * np.cos(t1)), (-0.1 * np.sin(t1), 0.1 * np.cos(t1)),
          color=PURPLE)
    arrow(a2, (0, 0), (1.2 * np.sin(t2), -1.2 * np.cos(t2)), color=PURPLE)
    a2.text(-1.7, 0.2, r"$n_1$", fontsize=10)
    a2.text(-1.7, -0.4, r"$n_2$", fontsize=10)
    a2.text(-1.15, 1.35, r"$L_1$", color=PURPLE, fontsize=10)
    a2.text(0.85, -1.4, r"$L_2$", color=PURPLE, fontsize=10)
    a2.text(0.3, 0.9, r"$\dfrac{L_1}{n_1^2} = \dfrac{L_2}{n_2^2}$", fontsize=10)
    fig.tight_layout()
    save(fig, "rad_conservation.png")


def inverse_carre():
    """Point source above a plane: inverse-square and cos^3 laws."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.6, 2.5),
                                 gridspec_kw={"width_ratios": [1.1, 1]})
    blank(a1, (-0.5, 3.2), (-0.7, 2.2))
    surface(a1, -0.4, 3.1, 0)
    h = 1.6
    a1.plot(0, h, "o", color=ORANGE, ms=7)
    a1.text(-0.15, h + 0.2, r"$I$", color=ORANGE, fontsize=10)
    a1.plot([0, 0], [0, h], color=GREY, lw=0.6, ls="--")
    a1.text(-0.25, h / 2, r"$h$", fontsize=10)
    x = 2.2
    a1.plot([0, x], [h, 0], color=BLUE, lw=0.9)
    a1.text(1.2, 0.95, r"$r$", color=BLUE, fontsize=10)
    a1.plot([x, x], [0, 0.9], color=GREY, lw=0.5)
    a1.add_patch(Arc((x, 0), 0.9, 0.9, theta1=90, theta2=180 - np.degrees(np.arctan(h / x)),
                     color=PURPLE))
    a1.text(x - 0.3, 0.5, r"$\theta$", color=PURPLE, fontsize=10)
    a1.add_patch(Arc((0, h), 0.9, 0.9, theta1=270, theta2=270 + np.degrees(np.arctan(x / h)),
                     color=PURPLE))
    a1.text(0.12, h - 0.65, r"$\theta$", color=PURPLE, fontsize=10)
    a1.plot([x - 0.2, x + 0.2], [0, 0], color=ORANGE, lw=4)
    a1.text(x, -0.4, r"$\mathrm{d}S$", ha="center", fontsize=10)
    a1.text(x + 0.1, -0.15, "", fontsize=8)
    a1.text(-0.4, 2.05, r"$E = \dfrac{I\cos\theta}{r^2} = \dfrac{I\cos^3\theta}{h^2}$",
            fontsize=9)
    xx = np.linspace(-3, 3, 400)
    a2.plot(xx, (1 + xx ** 2) ** -1.5, color=BLUE, label=r"$\cos^3\theta$")
    a2.plot(xx, (1 + xx ** 2) ** -2, color=ORANGE, ls="--",
            label=r"$\cos^4\theta$")
    a2.set_xlabel(r"$x / h$")
    a2.set_ylabel(r"$E\,h^2 / I$")
    a2.legend(frameon=False)
    a2.set_ylim(0, 1.05)
    fig.tight_layout()
    save(fig, "rad_inverse_carre.png")


def disque():
    """Irradiance from a Lambertian disc on its axis."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.6, 2.5),
                                 gridspec_kw={"width_ratios": [1.1, 1]})
    blank(a1, (-0.6, 3.4), (-1.5, 1.5))
    a1.plot([0, 0], [-1, 1], color=ORANGE, lw=5)
    a1.text(-0.35, 0.95, r"$L$", color=ORANGE, fontsize=10)
    d = 2.6
    a1.plot([d - 0.1, d + 0.1], [0, 0], color=BLUE, lw=0)
    a1.plot([d, d], [-0.2, 0.2], color=BLUE, lw=4)
    a1.text(d + 0.15, -0.45, r"$\mathrm{d}S$", color=BLUE, fontsize=10)
    a1.plot([0, d], [1, 0], color="k", lw=0.6)
    a1.plot([0, d], [-1, 0], color="k", lw=0.6)
    a1.plot([-0.2, d], [0, 0], color=GREY, lw=0.5, ls="-.")
    a1.add_patch(Arc((d, 0), 1.4, 1.4, theta1=180 - np.degrees(np.arctan(1 / d)),
                     theta2=180, color=PURPLE))
    a1.text(d - 0.95, 0.07, r"$\alpha$", color=PURPLE, fontsize=10)
    a1.annotate("", (0.15, 1), (0.15, 0), arrowprops=dict(arrowstyle="<->", lw=0.6))
    a1.text(0.22, 0.45, r"$R$", fontsize=10)
    a1.text(1.3, -0.25, r"$d$", fontsize=10)
    a1.text(-0.5, -1.45, r"$E = \pi L \sin^2\alpha = \pi L\dfrac{R^2}{R^2+d^2}$",
            fontsize=9)
    x = np.logspace(-1, 1.3, 300)  # d/R
    a2.loglog(x, 1 / (1 + x ** 2), color=BLUE, label=r"$\sin^2\alpha$")
    a2.loglog(x, 1 / x ** 2, color=ORANGE, ls="--", label=r"$(R/d)^2$")
    a2.axhline(1, color=GREY, lw=0.5, ls=":")
    a2.set_xlabel(r"$d / R$")
    a2.set_ylabel(r"$E / (\pi L)$")
    a2.set_ylim(1e-3, 3)
    a2.legend(frameon=False)
    fig.tight_layout()
    save(fig, "rad_disque.png")


def camera():
    """Camera equation: object radiance to image irradiance, cos^4 falloff."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.0, 2.6),
                                 gridspec_kw={"width_ratios": [1.5, 1]})
    blank(a1, (-4.2, 3.3), (-1.6, 1.6))
    a1.plot([-4.2, 3.3], [0, 0], color=GREY, lw=0.5, ls="-.")
    a1.add_patch(Ellipse((0, 0), 0.25, 2.0, fc="#d6eaf5", ec=BLUE, lw=0.8))
    a1.plot([0, 0], [1.0, 1.35], color="k", lw=2)
    a1.plot([0, 0], [-1.0, -1.35], color="k", lw=2)
    a1.plot([-4.0, -4.0], [-1.1, 1.1], color=ORANGE, lw=3)
    a1.plot([2.6, 2.6], [-1.3, 1.3], color="k", lw=2)
    a1.text(-4.0, 1.25, r"$L$", ha="center", color=ORANGE, fontsize=10)
    a1.text(2.6, 1.42, r"$E'$", ha="center", fontsize=10)
    for y in (1.0, -1.0):
        a1.plot([-4.0, 0, 2.6], [0, y, 0], color=BLUE, lw=0.6)
    # off-axis pencil
    yo, yi = 0.8, -0.8 * 2.6 / 4.0
    for y in (1.0, -1.0):
        a1.plot([-4.0, 0, 2.6], [yo, y, yi], color=GREEN, lw=0.5)
    a1.plot([0, 2.6], [0, yi], color=GREEN, lw=0.6, ls="--")
    a1.add_patch(Arc((0, 0), 2.0, 2.0, theta1=np.degrees(np.arctan(yi / 2.6)), theta2=0,
                     color=GREEN))
    a1.text(1.05, -0.32, r"$\theta$", color=GREEN, fontsize=9)
    a1.text(-0.25, 1.45, r"$D$", fontsize=10)
    a1.annotate("", (0, -1.5), (2.6, -1.5), arrowprops=dict(arrowstyle="<->", lw=0.6))
    a1.text(1.3, -1.45, r"$\approx f$", ha="center", va="bottom", fontsize=9)
    a1.text(-4.1, -1.55, r"$E' = \dfrac{\pi\,\tau\,L}{4N^2}\cos^4\theta,\ N = f/D$",
            fontsize=9)
    th = np.linspace(0, 60, 200)
    a2.plot(th, np.cos(np.radians(th)) ** 4, color=GREEN)
    a2.set_xlabel(r"$\theta$ (°)")
    a2.set_ylabel(r"$\cos^4\theta$")
    a2.set_xlim(0, 60)
    a2.set_ylim(0, 1.05)
    a2.grid(lw=0.3)
    fig.tight_layout()
    save(fig, "rad_camera.png")


def facteur_forme():
    """View factor between two parallel coaxial discs."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.6, 2.5),
                                 gridspec_kw={"width_ratios": [1, 1.1]})
    blank(a1, (-1.6, 1.8), (-0.5, 2.3))
    a1.add_patch(Ellipse((0, 0), 2.4, 0.5, fc=ORANGE, alpha=0.6, ec="k", lw=0.6))
    a1.add_patch(Ellipse((0, 1.8), 1.8, 0.38, fc=BLUE, alpha=0.5, ec="k", lw=0.6))
    a1.plot([0, 0], [0, 1.8], color=GREY, ls="--", lw=0.6)
    a1.text(0.08, 0.9, r"$h$", fontsize=10)
    a1.text(1.3, -0.1, r"$S_1,\ R_1$", color=ORANGE, fontsize=9)
    a1.text(1.0, 1.75, r"$S_2,\ R_2$", color=BLUE, fontsize=9)
    for x in (-0.7, 0.2, 0.8):
        arrow(a1, (x, 0.05), (x * 0.6, 1.7), color=GREY, lw=0.5, ms=5)
    x = np.linspace(0.05, 5, 300)  # h/R
    for r2, col in ((0.5, GREEN), (1.0, BLUE), (2.0, PURPLE)):
        R1, R2 = 1.0, r2
        hh = x
        r1, rr2 = R1 / hh, R2 / hh
        S = 1 + (1 + rr2 ** 2) / r1 ** 2
        F = 0.5 * (S - np.sqrt(S ** 2 - 4 * (rr2 / r1) ** 2))
        a2.plot(x, F, color=col, label=rf"$R_2/R_1 = {r2:g}$")
    a2.set_xlabel(r"$h / R_1$")
    a2.set_ylabel(r"$F_{1\to 2}$")
    a2.set_ylim(0, 1.02)
    a2.set_xlim(0, 5)
    a2.legend(frameon=False)
    fig.tight_layout()
    save(fig, "rad_facteur_forme.png")


# --- Chapitre 4 : sources ------------------------------------------------------

def lambert():
    """Polar emission diagrams."""
    fig = plt.figure(figsize=(6.4, 2.6))
    a1 = fig.add_subplot(1, 2, 1, projection="polar")
    th = np.linspace(-np.pi / 2, np.pi / 2, 300)
    a1.plot(th, np.ones_like(th), color=GREY, ls="--", label=r"$I_0$")
    a1.plot(th, np.cos(th), color=ORANGE, label=r"$I_0\cos\theta$")
    for n, col in ((4, BLUE), (20, PURPLE)):
        a1.plot(th, np.cos(th) ** n, color=col, label=rf"$I_0\cos^{{{n}}}\theta$")
    a1.set_theta_zero_location("N")
    a1.set_thetamin(-90)
    a1.set_thetamax(90)
    a1.set_rticks([0.5, 1])
    a1.set_yticklabels([])
    a1.legend(frameon=False, loc="lower left", bbox_to_anchor=(-0.35, -0.15), fontsize=6)
    a2 = fig.add_subplot(1, 2, 2)
    blank(a2, (-1.6, 1.6), (-0.4, 1.7))
    surface(a2, -1.4, 1.4, 0)
    a2.plot([-0.5, 0.5], [0, 0], color=ORANGE, lw=4)
    for t in np.radians([0, 30, 60, 80]):
        for s in (1, -1):
            w = np.cos(t)
            a2.plot([0, s * 1.4 * np.sin(t)], [0, 1.4 * np.cos(t)], color=GREY, lw=0.4)
            a2.plot(*(1.4 * np.array([s * np.sin(t), np.cos(t)])[:, None]
                      + 0.25 * w * np.array([np.cos(t), -s * np.sin(t)])[:, None]
                      * np.array([-1, 1])), color=GREEN, lw=2.5)
    a2.text(-1.5, 1.5, r"$L(\theta) = L_0$", fontsize=9)
    a2.text(0.3, 1.5, r"$\mathrm{d}S\cos\theta$", color=GREEN, fontsize=9)
    fig.tight_layout()
    save(fig, "rad_lambert.png")


def lambert_integrale():
    """Integration of L cos(theta) over the hemisphere: M = pi L."""
    fig, ax = plt.subplots(figsize=(4.6, 2.5))
    blank(ax, (-1.6, 1.8), (-0.3, 1.6))
    t = np.linspace(0, np.pi, 200)
    ax.plot(np.cos(t), np.sin(t), color=GREY, lw=0.6)
    surface(ax, -1.4, 1.4, 0)
    ax.plot([-0.12, 0.12], [0, 0], color=ORANGE, lw=4)
    for th in np.radians(np.arange(-80, 81, 10)):
        r = np.cos(th)
        arrow(ax, (0, 0), (r * np.sin(th), r * np.cos(th)), color=ORANGE, lw=0.6, ms=4)
    # ring
    th0, dth = np.radians(50), np.radians(10)
    tt = np.linspace(th0, th0 + dth, 20)
    ax.plot(np.sin(tt), np.cos(tt), color=BLUE, lw=4)
    ax.plot(-np.sin(tt), np.cos(tt), color=BLUE, lw=4)
    ax.plot([-np.sin(th0 + dth / 2), np.sin(th0 + dth / 2)],
            [np.cos(th0 + dth / 2)] * 2, color=BLUE, lw=0.5, ls=":")
    ax.text(0.95, 0.75, r"$2\pi\sin\theta\,\mathrm{d}\theta$", color=BLUE, fontsize=9)
    ax.text(-1.7, 1.45, r"$M = \int_0^{\pi/2} L\cos\theta\,2\pi\sin\theta\,"
            r"\mathrm{d}\theta = \pi L$", fontsize=9)
    save(fig, "rad_lambert_integrale.png")


def planck_fig():
    """Planck curves and Wien's displacement law."""
    fig, ax = plt.subplots(figsize=(4.8, 3.0))
    lam = np.logspace(-7.3, -4, 600)
    for T, col in ((300, RED), (1000, ORANGE), (3000, "#e6ab02"), (5800, GREEN),
                   (10000, BLUE)):
        ax.loglog(lam * 1e6, planck(lam, T) * 1e-6, color=col, label=rf"${T}$ K")
    Ts = np.logspace(2.3, 4.1, 50)
    lm = 2898e-6 / Ts
    ax.loglog(lm * 1e6, planck(lm, Ts) * 1e-6, color="k", ls="--", lw=0.7,
              label=r"$\lambda_{\max}T = 2898\ \mu$m K")
    ax.axvspan(0.38, 0.78, color="0.85", zorder=0)
    ax.set_xlim(0.1, 100)
    ax.set_ylim(1e-3, 1e9)
    ax.set_xlabel(r"$\lambda$ ($\mu$m)")
    ax.set_ylabel(r"$L^0_\lambda$ (W m$^{-2}$ sr$^{-1}$ $\mu$m$^{-1}$)")
    ax.legend(frameon=False, fontsize=6, loc="upper right", ncol=2)
    fig.tight_layout()
    save(fig, "rad_planck.png")


def emissivite():
    """Black, grey and selective emitters at the same temperature."""
    fig, ax = plt.subplots(figsize=(4.6, 2.5))
    lam = np.linspace(0.3, 12, 600)
    T = 1200
    L0 = planck(lam * 1e-6, T) * 1e-6
    eps_sel = 0.15 + 0.75 * np.exp(-((lam - 2.0) / 0.5) ** 2)
    ax.plot(lam, L0, color="k", label=r"$\varepsilon = 1$")
    ax.plot(lam, 0.6 * L0, color=BLUE, ls="--", label=r"$\varepsilon = 0.6$")
    ax.plot(lam, eps_sel * L0, color=ORANGE, label=r"$\varepsilon(\lambda)$")
    ax2 = ax.twinx()
    ax2.plot(lam, eps_sel, color=ORANGE, lw=0.6, ls=":")
    ax2.set_ylim(0, 1.05)
    ax2.set_ylabel(r"$\varepsilon(\lambda)$", color=ORANGE)
    ax.set_xlabel(r"$\lambda$ ($\mu$m)")
    ax.set_ylabel(r"$L_\lambda$ (W m$^{-2}$ sr$^{-1}$ $\mu$m$^{-1}$)")
    ax.set_xlim(0.3, 12)
    ax.set_ylim(0)
    ax.text(7.5, L0.max() * 0.85, r"$T = 1200$ K", fontsize=7)
    ax.legend(frameon=False, loc="center right")
    fig.tight_layout()
    save(fig, "rad_emissivite.png")


def soleil():
    """Sun as seen from the Earth: angular size and irradiance."""
    fig, ax = plt.subplots(figsize=(5.6, 2.0))
    blank(ax, (-0.8, 6.2), (-1.1, 1.1))
    ax.add_patch(Circle((0, 0), 0.75, fc="#f6c344", ec=ORANGE))
    ax.text(0, 0, r"$T_s,\ R_s$", ha="center", va="center", fontsize=9)
    ax.add_patch(Circle((5.6, 0), 0.12, fc=BLUE))
    ax.plot([0, 5.6], [0.75, 0], color="k", lw=0.5)
    ax.plot([0, 5.6], [-0.75, 0], color="k", lw=0.5)
    ax.plot([0, 5.6], [0, 0], color=GREY, lw=0.5, ls="-.")
    ax.add_patch(Arc((5.6, 0), 2.0, 2.0, theta1=180 - 7.6, theta2=180 + 7.6, color=PURPLE))
    ax.text(4.35, 0.2, r"$2\alpha_s \approx 0.53°$", color=PURPLE, fontsize=8)
    ax.text(2.6, -0.3, r"$D_{TS}$", fontsize=9)
    ax.text(5.5, -0.45, r"$E_s$", color=BLUE, fontsize=9)
    save(fig, "rad_soleil.png")


# --- Chapitre 5 : surfaces -----------------------------------------------------

def brdf_geometrie():
    """BRDF geometry (3D)."""
    fig = plt.figure(figsize=(4.4, 3.4))
    ax = fig.add_subplot(projection="3d")
    ax.view_init(elev=20, azim=-60)
    X, Y = np.meshgrid([-1, 1], [-1, 1])
    ax.plot_surface(X, Y, 0 * X, color="0.85", alpha=0.6)
    ax.quiver(0, 0, 0, 0, 0, 1.2, color=GREY, lw=0.8, arrow_length_ratio=0.06)
    ax.text(0, 0, 1.28, r"$\vec n$", color=GREY)
    ti, pi_, tr, pr = np.radians(45), np.radians(200), np.radians(35), np.radians(20)
    di = np.array([np.sin(ti) * np.cos(pi_), np.sin(ti) * np.sin(pi_), np.cos(ti)])
    dr = np.array([np.sin(tr) * np.cos(pr), np.sin(tr) * np.sin(pr), np.cos(tr)])
    ax.quiver(*(1.1 * di), *(-1.05 * di), color=BLUE, lw=1.5, arrow_length_ratio=0.1)
    ax.quiver(0, 0, 0, *(1.1 * dr), color=ORANGE, lw=1.5, arrow_length_ratio=0.1)
    ax.text(*(1.2 * di), r"$L_i,\ \mathrm{d}\Omega_i$", color=BLUE)
    ax.text(*(1.2 * dr), r"$L_r$", color=ORANGE)
    for d, t, col, lab in ((di, ti, BLUE, r"$\theta_i$"), (dr, tr, ORANGE, r"$\theta_r$")):
        s = np.linspace(0, t, 20)
        ph = np.arctan2(d[1], d[0])
        ax.plot(0.4 * np.sin(s) * np.cos(ph), 0.4 * np.sin(s) * np.sin(ph),
                0.4 * np.cos(s), color=col)
        ax.text(0.5 * np.sin(t / 2) * np.cos(ph), 0.5 * np.sin(t / 2) * np.sin(ph),
                0.5 * np.cos(t / 2), lab, color=col)
        ax.plot([0, d[0]], [0, d[1]], [0, 0], color=col, lw=0.5, ls="--")
    s = np.linspace(pr, pi_, 30)
    ax.plot(0.35 * np.cos(s), 0.35 * np.sin(s), 0 * s, color=GREEN)
    ax.text(0.25, 0.42, 0, r"$\varphi_i-\varphi_r$", color=GREEN)
    ax.set_xlim(-1, 1)
    ax.set_ylim(-1, 1)
    ax.set_zlim(0, 1.2)
    ax.axis("off")
    ax.text2D(0.0, 0.02, r"$f_r = \dfrac{\mathrm{d}L_r}{L_i\cos\theta_i\,"
              r"\mathrm{d}\Omega_i}$  (sr$^{-1}$)", transform=ax.transAxes, fontsize=10)
    save(fig, "rad_brdf_geometrie.png")


def brdf_types():
    """Typical reflection lobes."""
    fig, axs = plt.subplots(1, 4, figsize=(8.0, 2.0))
    ti = np.radians(40)
    th = np.linspace(-np.pi / 2, np.pi / 2, 400)
    lobes = (np.full_like(th, 0.9),
             None,
             0.25 + 0.9 * np.exp(-((th - ti) / 0.15) ** 2),
             0.25 + 0.9 * np.exp(-((th + ti) / 0.15) ** 2))
    for k, (ax, lobe) in enumerate(zip(axs, lobes)):
        blank(ax, (-1.4, 1.4), (-0.3, 1.4))
        surface(ax, -1.2, 1.2, 0)
        arrow(ax, (-1.2 * np.sin(ti), 1.2 * np.cos(ti)), (-0.05 * np.sin(ti), 0.05 * np.cos(ti)),
              color=BLUE, lw=1)
        if lobe is None:
            arrow(ax, (0, 0), (1.2 * np.sin(ti), 1.2 * np.cos(ti)), color=ORANGE, lw=1.6)
        else:
            r = lobe * np.cos(th) if k == 0 else lobe
            ax.fill(np.r_[0, r * np.sin(th), 0], np.r_[0, r * np.cos(th), 0],
                    fc=ORANGE, alpha=0.35, ec=ORANGE)
        ax.text(0, -0.28, "abcd"[k], ha="center", fontsize=9)
    fig.tight_layout()
    save(fig, "rad_brdf_types.png")


def fresnel():
    """Fresnel reflectance of a dielectric interface."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.6, 2.4))
    th = np.radians(np.linspace(0, 89.9, 500))

    def R(n1, n2):
        st = n1 / n2 * np.sin(th)
        ok = st < 1
        ct = np.sqrt(np.clip(1 - st ** 2, 0, None))
        rs = (n1 * np.cos(th) - n2 * ct) / (n1 * np.cos(th) + n2 * ct)
        rp = (n1 * ct - n2 * np.cos(th)) / (n1 * ct + n2 * np.cos(th))
        Rs, Rp = np.where(ok, rs ** 2, 1), np.where(ok, rp ** 2, 1)
        return Rs, Rp
    for ax, (n1, n2) in ((a1, (1.0, 1.5)), (a2, (1.5, 1.0))):
        Rs, Rp = R(n1, n2)
        d = np.degrees(th)
        ax.plot(d, Rs, color=BLUE, label=r"$R_s$")
        ax.plot(d, Rp, color=ORANGE, label=r"$R_p$")
        ax.plot(d, (Rs + Rp) / 2, color="k", ls="--", label=r"$R$")
        ax.set_xlim(0, 90)
        ax.set_ylim(0, 1.02)
        ax.set_xlabel(r"$\theta_i$ (°)")
        ax.set_title(rf"$n_1 = {n1:g} \to n_2 = {n2:g}$")
        ax.grid(lw=0.3)
    a1.set_ylabel("R")
    a1.legend(frameon=False)
    fig.tight_layout()
    save(fig, "rad_fresnel.png")


def sphere_integrante():
    """Integrating sphere."""
    fig, ax = plt.subplots(figsize=(4.4, 3.0))
    blank(ax, (-2.6, 2.4), (-2.1, 1.7))
    ax.add_patch(Circle((0, 0), 1.3, fc="white", ec="k", lw=3))
    ax.add_patch(Circle((0, 0), 1.22, fc="#fbfbf3", ec=GREY, lw=0.4))
    # input port (left), detector port (top), baffle
    ax.add_patch(Rectangle((-1.45, -0.18), 0.3, 0.36, fc="white", ec="none", zorder=3))
    ax.add_patch(Rectangle((-0.17, 1.13), 0.34, 0.3, fc="white", ec="none", zorder=3))
    arrow(ax, (-2.5, 0), (-1.25, 0), color=RED, lw=1.5)
    ax.text(-2.5, 0.12, r"$\Phi_0$", color=RED, fontsize=10)
    ax.add_patch(Rectangle((-0.22, 1.38), 0.44, 0.22, fc="0.3"))
    ax.text(0.32, 1.45, r"$E_d$", fontsize=10)
    ax.plot([-0.25, 0.25], [0.75, 0.75], color="k", lw=2)
    # multiple bounces
    rng = np.random.default_rng(3)
    p = np.array([-1.2, 0.0])
    q = np.array([1.2, -0.3])
    pts = [p, q]
    for _ in range(6):
        a = rng.uniform(0, 2 * np.pi)
        pts.append(1.2 * np.array([np.cos(a), np.sin(a)]))
    for a, b in zip(pts[:-1], pts[1:]):
        ax.plot(*np.array([a, b]).T, color=ORANGE, lw=0.5)
    ax.text(-0.5, -0.9, r"$\rho_w$", fontsize=10)
    ax.text(0, -1.75, r"$E = \dfrac{\Phi_0}{4\pi R^2}\,\dfrac{\rho_w}{1-\rho_w}$",
            fontsize=9, ha="center")
    save(fig, "rad_sphere_integrante.png")


# --- Chapitre 6 : photométrie --------------------------------------------------

def vlambda():
    """Photopic and scotopic luminous efficiency."""
    fig, ax = plt.subplots(figsize=(4.8, 2.6))
    lam = np.linspace(380, 780, 400)
    ax.plot(lam, v_lambda(lam), color="k", label=r"$V(\lambda)$")
    ax.plot(lam, v_prime(lam), color=BLUE, ls="--", label=r"$V'(\lambda)$")
    for x in np.arange(380, 780, 2):
        ax.axvspan(x, x + 2, ymin=0, ymax=0.04, color=_rgb(x), lw=0)
    ax.axvline(555, color=GREY, lw=0.5, ls=":")
    ax.axvline(507, color=BLUE, lw=0.5, ls=":")
    ax.text(557, 1.03, "555", fontsize=6)
    ax.text(470, 1.03, "507", fontsize=6, color=BLUE)
    ax.set_xlim(380, 780)
    ax.set_ylim(0, 1.1)
    ax.set_xlabel(r"$\lambda$ (nm)")
    ax.legend(frameon=False)
    ax.text(640, 0.6, r"$K_m = 683$ lm/W" + "\n" + r"$K'_m = 1700$ lm/W", fontsize=7)
    fig.tight_layout()
    save(fig, "rad_vlambda.png")


def _rgb(lam):
    lam = float(lam)
    if lam < 440:
        r, g, b = -(lam - 440) / 60, 0, 1
    elif lam < 490:
        r, g, b = 0, (lam - 440) / 50, 1
    elif lam < 510:
        r, g, b = 0, 1, -(lam - 510) / 20
    elif lam < 580:
        r, g, b = (lam - 510) / 70, 1, 0
    elif lam < 645:
        r, g, b = 1, -(lam - 645) / 65, 0
    else:
        r, g, b = 1, 0, 0
    f = 1.0
    if lam < 420:
        f = 0.3 + 0.7 * (lam - 380) / 40
    elif lam > 700:
        f = 0.3 + 0.7 * (780 - lam) / 80
    return (r * f, g * f, b * f)


def efficacite():
    """Luminous efficacy of a blackbody vs temperature."""
    fig, ax = plt.subplots(figsize=(4.6, 2.5))
    T = np.linspace(1000, 20000, 300)
    lam = np.linspace(360, 830, 800) * 1e-9
    lamf = np.logspace(-7.5, -3.3, 20000)
    K = []
    for t in T:
        num = 683 * np.trapezoid(v_lambda(lam * 1e9) * planck(lam, t), lam)
        den = np.trapezoid(planck(lamf, t), lamf)
        K.append(num / den)
    K = np.array(K)
    ax.plot(T, K, color=ORANGE)
    i = np.argmax(K)
    ax.plot(T[i], K[i], "o", color=ORANGE, ms=3)
    ax.text(T[i] + 400, K[i] + 2, rf"$\approx {K[i]:.0f}$ lm/W, $T \approx {T[i]:.0f}$ K",
            fontsize=7)
    for t, lab in ((2856, "A"), (5800, r"$\odot$")):
        ax.axvline(t, color=GREY, lw=0.5, ls=":")
        ax.text(t + 150, 5, lab, fontsize=7)
    ax.set_xlabel(r"$T$ (K)")
    ax.set_ylabel(r"$K$ (lm/W)")
    ax.set_xlim(1000, 20000)
    ax.set_ylim(0, 110)
    fig.tight_layout()
    save(fig, "rad_efficacite.png")
    return T[i], K[i]


# --- Chapitre 7 : détection ----------------------------------------------------

def responsivite():
    """Responsivity of quantum and thermal detectors."""
    fig, ax = plt.subplots(figsize=(4.6, 2.6))
    lam = np.linspace(0.2, 1.3, 400)
    ideal = np.where(lam <= 1.1, lam / 1.24, 0)
    eta = np.clip(np.where(lam < 1.0, 0.9 * (1 - np.exp(-(lam - 0.3) / 0.12)),
                           0.9 * np.exp(-((lam - 1.0) / 0.06) ** 2)), 0, None)
    eta = np.where(lam < 0.3, 0, eta)
    ax.plot(lam, ideal, color="k", ls="--", label=r"$\eta = 1$")
    ax.plot(lam, eta * lam / 1.24, color=BLUE, label=r"$\eta(\lambda)$ (Si)")
    ax.axhline(0.35, color=ORANGE, label=r"$\mathcal{R}_{th}$")
    ax.axvline(1.1, color=GREY, lw=0.5, ls=":")
    ax.text(1.11, 0.05, r"$\lambda_c$", fontsize=8)
    ax.set_xlabel(r"$\lambda$ ($\mu$m)")
    ax.set_ylabel(r"$\mathcal{R}$ (A/W)")
    ax.set_xlim(0.2, 1.3)
    ax.set_ylim(0, 1.0)
    ax.legend(frameon=False, loc="upper left")
    ax.text(0.62, 0.88, r"$\mathcal{R} = \dfrac{\eta\,e\,\lambda}{hc}$", fontsize=9)
    fig.tight_layout()
    save(fig, "rad_responsivite.png")


def snr():
    """SNR vs signal: read-noise, shot-noise regimes."""
    fig, ax = plt.subplots(figsize=(4.6, 2.8))
    S = np.logspace(0, 6, 300)  # signal electrons
    sr, D = 10.0, 50.0
    ax.loglog(S, S / np.sqrt(S + D + sr ** 2), color="k", label=r"$\mathrm{SNR}$")
    ax.loglog(S, np.sqrt(S), color=BLUE, ls="--", label=r"$\sqrt{N_s}$")
    ax.loglog(S, S / np.sqrt(D + sr ** 2), color=ORANGE, ls="--",
              label=r"$N_s/\sqrt{N_d+\sigma_r^2}$")
    ax.axvline(D + sr ** 2, color=GREY, lw=0.5, ls=":")
    ax.set_xlabel(r"$N_s$ (e$^-$)")
    ax.set_ylabel("SNR")
    ax.set_ylim(0.05, 2e3)
    ax.set_xlim(1, 1e6)
    ax.legend(frameon=False, loc="upper left")
    ax.text(200, 0.15, r"$N_d + \sigma_r^2$", fontsize=7, color=GREY)
    fig.tight_layout()
    save(fig, "rad_snr.png")


def chaine():
    """Radiometric measurement chain: source to digital count."""
    fig, ax = plt.subplots(figsize=(8.0, 1.9))
    blank(ax, (0, 16), (-1.4, 1.6))
    boxes = ((0.2, r"$L_\lambda$", "#fbe3c4"),
             (3.4, r"$\tau_a(\lambda)$", "#e3f0f8"),
             (6.6, r"$G,\ \tau_o(\lambda)$", "#e3f0f8"),
             (9.8, r"$\mathcal{R}(\lambda)$", "#e5f4ec"),
             (13.0, r"$g,\ \mathrm{ADU}$", "#efe3f3"))
    for x, lab, col in boxes:
        ax.add_patch(FancyBboxPatch((x, -0.5), 2.6, 1.0, boxstyle="round,pad=0.08",
                                    fc=col, ec="k", lw=0.6))
        ax.text(x + 1.3, 0, lab, ha="center", va="center", fontsize=10)
    for x in (2.9, 6.1, 9.3, 12.5):
        arrow(ax, (x, 0), (x + 0.45, 0), color="k")
    ax.text(8.0, 1.15, r"$S = g\,t_{int}\int G\,\tau_a\,\tau_o\,\mathcal{R}\,"
            r"L_\lambda\,\mathrm{d}\lambda$", ha="center", fontsize=11)
    for x, s in zip((1.5, 4.7, 7.9, 11.1, 14.3), "12345"):
        ax.text(x, -1.0, s, ha="center", fontsize=9, color=GREY)
    save(fig, "rad_chaine.png")


def etalonnage():
    """Traceability chain for radiometric calibration."""
    fig, ax = plt.subplots(figsize=(7.6, 1.7))
    blank(ax, (0, 15.5), (-1.0, 1.0))
    items = (r"$T_{\mathrm{fus}}$", r"$L^0_\lambda(T)$", r"$L_{\mathrm{ref}}$",
             r"$k = L/S$", r"$L = k\,S$")
    cols = ("#efe3f3", "#fbe3c4", "#fbe3c4", "#e5f4ec", "#e3f0f8")
    for i, (lab, col) in enumerate(zip(items, cols)):
        x = 0.2 + 3.1 * i
        ax.add_patch(FancyBboxPatch((x, -0.45), 2.4, 0.9, boxstyle="round,pad=0.08",
                                    fc=col, ec="k", lw=0.6))
        ax.text(x + 1.2, 0, lab, ha="center", va="center", fontsize=10)
        if i < 4:
            arrow(ax, (x + 2.55, 0), (x + 3.0, 0), color="k")
        ax.text(x + 1.2, -0.8, str(i + 1), ha="center", fontsize=9, color=GREY)
    save(fig, "rad_etalonnage.png")


if __name__ == "__main__":
    angles()
    angle_solide_spherique()
    cone()
    etendue()
    etendue_optique()
    grandeurs()
    luminance()
    spectral()
    conservation()
    inverse_carre()
    disque()
    camera()
    facteur_forme()
    lambert()
    lambert_integrale()
    planck_fig()
    emissivite()
    soleil()
    brdf_geometrie()
    brdf_types()
    fresnel()
    sphere_integrante()
    vlambda()
    print("K_max", efficacite())
    responsivite()
    snr()
    chaine()
    etalonnage()
