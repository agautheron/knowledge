"""Figures des notes de cours « Comparer MCX et Redbird ».

À lancer depuis la racine du dépôt avec ``PYTHONPATH=.`` (utilise
``style.py``). Les schémas sont dessinés ici ; les courbes lisent
``donnees.json``, produit une fois pour toutes par ``calculs.py`` (Redbird
et Monte Carlo CPU). Les libellés n'utilisent que des symboles, pour servir
aux versions française et anglaise.
"""
import json
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import LogNorm  # noqa: E402
from matplotlib.patches import (Circle, FancyArrowPatch, Polygon,  # noqa: E402
                                Rectangle)

import style  # noqa: E402,F401

OUT = Path(__file__).resolve().parent
D = json.loads((OUT / "donnees.json").read_text())
BLUE, ORANGE, GREEN, PURPLE, RED, GREY = ("#1f6f9f", "#d95f02", "#1b9e77",
                                          "#7b3294", "#c0392b", "0.45")
MUA, MUSP, N_IN, REFF = D["mua"], D["musp"], D["n"], D["reff"]
DIFF = 1.0 / (3.0 * (MUA + MUSP))
ZB = 2 * DIFF * (1 + REFF) / (1 - REFF)
LTR = 1.0 / (MUA + MUSP)


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight", dpi=200)
    plt.close(fig)


def arrow(ax, p, q, color="k", lw=1.0, ms=8, style="-|>"):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=ms,
                                 color=color, lw=lw, shrinkA=0, shrinkB=0))


def blank(ax, xlim, ylim):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")


def semi_inf(rho, z, mua=MUA):
    """Fluence de diffusion, milieu semi-infini, source à z0 = 1/mu_t'."""
    mueff = np.sqrt(mua / DIFF)
    z0 = 1.0 / (mua + MUSP)
    r1 = np.sqrt(rho ** 2 + (z - z0) ** 2)
    r2 = np.sqrt(rho ** 2 + (z + z0 + 2 * ZB) ** 2)
    return (np.exp(-mueff * r1) / r1 - np.exp(-mueff * r2) / r2) / (4 * np.pi * DIFF)


# --- Chapitre 1 : deux modèles, un même repère ----------------------------------

def modeles():
    """MC (photon paths, pencil beam) versus diffusion (point source, image)."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 3.0))
    rng = np.random.default_rng(7)
    for ax in (a1, a2):
        blank(ax, (-1, 13), (-6.4, 4.6))
        ax.add_patch(Rectangle((-1, -6.4), 14, 6.4, fc="#f3efe6", ec="none"))
        ax.plot([-1, 13], [0, 0], color="k", lw=0.8)
    # MC : marches aléatoires dans le milieu (y < 0)
    cols = [BLUE, ORANGE, GREEN, PURPLE, RED]
    k = 0
    while k < 5:
        p = np.array([2.0, 0.0])
        pts = [p.copy()]
        u = np.array([0.0, -1.0])
        for _ in range(400):
            q = p + rng.exponential(0.45) * u
            if q[1] > 0:  # sortie par la surface
                q = p + (-p[1] / u[1]) * u
                pts.append(q)
                break
            pts.append(q)
            p = q
            a = rng.uniform(0, 2 * np.pi)
            u = np.array([np.cos(a), np.sin(a)])
        pts = np.array(pts)
        # on garde des trajectoires assez profondes, sorties loin de la source
        if (pts[:, 1].min() > -2.0 or pts[:, 1].min() < -5.0 or pts[-1, 1] < 0
                or not 4 < pts[-1, 0] < 11 or pts[:, 0].min() < -0.5
                or len(pts) > 160):
            continue
        pts[:, 0] = np.clip(pts[:, 0], -0.9, 12.9)
        pts[:, 1] = np.clip(pts[:, 1], -6.3, 0)
        a1.plot(pts[:, 0], pts[:, 1], lw=0.5, color=cols[k], alpha=0.85)
        k += 1
    arrow(a1, (2, 2.2), (2, 0.05), color=RED, lw=1.4)
    a1.text(2.35, 1.3, r"$\delta(\mathbf{r})\,\delta(t)$", fontsize=8, color=RED)
    a1.add_patch(Rectangle((8.6, 0), 2.0, 0.35, fc=GREEN, ec="k", lw=0.5))
    a1.text(9.6, 0.75, r"$r_d$", ha="center", fontsize=8)
    a1.text(7, -5.8, r"$\mu_a,\ \mu_s,\ g,\ n$", ha="center", fontsize=9)
    a1.text(-0.8, 3.9, "MC", fontsize=9, weight="bold")
    # diffusion : source à l_tr, image au-dessus de la frontière extrapolée
    z0, zb = 1.4, 1.1
    a2.plot([-1, 13], [zb, zb], color=GREY, lw=0.8, ls="--")
    a2.text(12.9, zb + 0.15, r"$z = -z_b$", ha="right", fontsize=8, color=GREY)
    for r in (1.2, 2.2, 3.4):
        a2.add_patch(Circle((2, -z0), r, fc="none", ec=RED, lw=0.4, alpha=0.6,
                            clip_on=True))
    a2.add_patch(Circle((2, -z0), 0.25, fc=RED, ec="k", lw=0.5))
    a2.text(2.45, -z0 - 0.05, r"$+$", fontsize=9, va="center", color=RED)
    a2.add_patch(Circle((2, z0 + 2 * zb), 0.25, fc="white", ec=RED, lw=0.8))
    a2.text(2.45, z0 + 2 * zb, r"$-$", fontsize=9, va="center", color=RED)
    arrow(a2, (0.9, 0), (0.9, -z0), color=RED, lw=0.6, ms=5)
    a2.text(0.75, -0.7, r"$\ell_{tr}$", fontsize=8, color=RED, ha="right")
    a2.add_patch(Circle((9.6, -z0), 0.2, fc=GREEN, ec="k", lw=0.5))
    arrow(a2, (9.6, 0.0), (9.6, -z0 + 0.22), color=GREEN, lw=0.8, ms=6)
    a2.text(9.85, -0.7, r"$\ell_{tr}$", fontsize=8, color=GREEN)
    a2.text(7, -5.8, r"$\mu_a,\ D = 1/(3\mu_t'),\ R_{eff}(n)$", ha="center",
            fontsize=9)
    a2.text(-0.8, 3.9, "FEM", fontsize=9, weight="bold")
    fig.tight_layout()
    save(fig, "mr_modeles.png")


def grille():
    """Voxels of MCX versus nodes of the mesh, issrcfrom0 convention."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 2.9),
                                 gridspec_kw={"width_ratios": [1.25, 1]})
    blank(a1, (-2.6, 6.2), (-1.6, 4.4))
    for i in range(5):
        a1.plot([i, i], [0, 4], color="k", lw=0.5)
        a1.plot([0, 4], [i, i], color="k", lw=0.5)
    for i in range(5):
        for j in range(5):
            a1.plot(i, j, "o", color=BLUE, ms=3.5)
    for i in range(4):
        for j in range(4):
            a1.plot(i + 0.5, j + 0.5, "x", color=ORANGE, ms=4)
    for i in range(5):
        a1.text(i, -0.45, f"{i}", ha="center", fontsize=7, color=BLUE)
        a1.text(i, -1.05, f"{i + 1}", ha="center", fontsize=7, color=GREY)
    a1.text(-0.3, -0.45, "issrcfrom0 = 1", ha="right", fontsize=6.5, color=BLUE)
    a1.text(-0.3, -1.05, "issrcfrom0 = 0", ha="right", fontsize=6.5, color=GREY)
    a1.add_patch(Rectangle((1, 2), 1, 1, fc=ORANGE, alpha=0.18, ec="none"))
    a1.plot(4.6, 3.6, "o", color=BLUE, ms=3.5)
    a1.text(4.8, 3.6, r"$\phi_{node}$", va="center", fontsize=8)
    a1.plot(4.6, 2.9, "x", color=ORANGE, ms=4)
    a1.text(4.8, 2.9, r"$\phi_{vox}$", va="center", fontsize=8)
    a1.text(4.45, 1.9, r"$\phi_{vox} \approx \frac{1}{8}\sum_{8}\phi_{node}$",
            fontsize=8)
    # cube découpé en 6 tétraèdres
    ax = a2
    blank(ax, (-0.3, 3.3), (-0.4, 3.2))
    o = np.array([0.0, 0.0])
    ex, ey, ez = np.array([2.0, 0]), np.array([0.9, 0.7]), np.array([0, 2.0])
    P = {k: o + k[0] * ex + k[1] * ey + k[2] * ez for k in
         [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]}
    aretes = [((0, 0, 0), (1, 0, 0)), ((0, 0, 0), (0, 1, 0)), ((0, 0, 0), (0, 0, 1)),
              ((1, 0, 0), (1, 1, 0)), ((1, 0, 0), (1, 0, 1)), ((0, 1, 0), (1, 1, 0)),
              ((0, 1, 0), (0, 1, 1)), ((0, 0, 1), (1, 0, 1)), ((0, 0, 1), (0, 1, 1)),
              ((1, 1, 0), (1, 1, 1)), ((1, 0, 1), (1, 1, 1)), ((0, 1, 1), (1, 1, 1))]
    for a, b in aretes:
        ax.plot(*zip(P[a], P[b]), color="k", lw=0.6)
    ax.plot(*zip(P[(0, 0, 0)], P[(1, 1, 1)]), color=RED, lw=1.2)
    tet = [P[(0, 0, 0)], P[(1, 0, 0)], P[(1, 1, 0)], P[(1, 1, 1)]]
    for f in ((0, 1, 3), (1, 2, 3), (0, 1, 2)):
        ax.add_patch(Polygon([tet[q] for q in f], closed=True, fc=GREEN,
                             alpha=0.18, ec="none"))
    for a_ in range(4):
        for b_ in range(a_ + 1, 4):
            ax.plot(*zip(tet[a_], tet[b_]), color=GREEN, lw=1.2)
    for k, p in P.items():
        ax.plot(*p, "o", color=BLUE, ms=3)
    ax.text(1.5, -0.35, r"$6\times$ tet", ha="center", fontsize=8, color=GREEN)
    fig.tight_layout()
    save(fig, "mr_grille.png")


def detecteurs():
    """Three ways to read a 'detector' value."""
    fig, axs = plt.subplots(1, 3, figsize=(7.2, 2.3))
    titres = ["(a)", "(b)", "(c)"]
    for ax, t in zip(axs, titres):
        blank(ax, (-2.6, 2.6), (-2.6, 1.4))
        ax.add_patch(Rectangle((-2.6, -2.6), 5.2, 2.6, fc="#f3efe6", ec="none"))
        ax.plot([-2.6, 2.6], [0, 0], color="k", lw=0.8)
        ax.text(-2.5, 1.0, t, fontsize=9)
    # (a) bloc de voxels (avgsize)
    for i in range(-1, 2):
        for j in range(-3, 0):
            axs[0].add_patch(Rectangle((i * 0.6 - 0.3, j * 0.6 + 0.0), 0.6, 0.6,
                                       fc=ORANGE if j == -1 else "#fde0c5",
                                       ec="k", lw=0.4))
    axs[0].text(0, 0.45, r"$\langle\phi\rangle_{vox}$", ha="center", fontsize=8)
    # (b) disque détecteur, photons sortants
    axs[1].add_patch(Rectangle((-1.0, -0.12), 2.0, 0.24, fc=GREEN, ec="k", lw=0.5))
    for x0, a in ((-1.5, 70), (-0.4, 100), (0.5, 80), (1.6, 60)):
        th = np.radians(a)
        arrow(axs[1], (x0 - 0.9 * np.cos(th), -1.6), (x0, 0.0), color=BLUE, lw=0.7, ms=5)
        if abs(x0) < 1.0:
            arrow(axs[1], (x0, 0.0), (x0 + 0.5 * np.cos(th), 0.7), color=BLUE, lw=0.7, ms=5)
    axs[1].text(0, 0.95, r"$R = \sum w / (N\,\pi r_d^2)$", ha="center", fontsize=7)
    # (c) point Redbird enfoncé de l_tr
    axs[2].add_patch(Circle((0, -0.9), 0.14, fc=GREEN, ec="k", lw=0.5))
    arrow(axs[2], (0, 0), (0, -0.75), color=GREEN, lw=0.8, ms=6)
    axs[2].text(0.2, -0.45, r"$\ell_{tr}$", fontsize=8, color=GREEN)
    axs[2].text(0, 0.45, r"$\phi(\mathbf{r}_d + \ell_{tr}\,\hat{\mathbf{n}})$",
                ha="center", fontsize=8)
    fig.tight_layout()
    save(fig, "mr_detecteurs.png")


def ordre():
    """Ordering of source-detector pairs in Jacobian columns."""
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.4, 1.8))
    ns, nd = 2, 3
    cs = [BLUE, ORANGE]
    for ax, mode in ((a1, "mcx"), (a2, "rb")):
        blank(ax, (-2.3, 6.2), (-0.15, 1.2))
        pairs = ([(s, d) for s in range(ns) for d in range(nd)] if mode == "mcx"
                 else [(s, d) for d in range(nd) for s in range(ns)])
        for k, (s, d) in enumerate(pairs):
            ax.add_patch(Rectangle((k, 0), 0.95, 1, fc=cs[s], alpha=0.25 + 0.25 * d,
                                   ec="k", lw=0.4))
            ax.text(k + 0.47, 0.5, f"s{s + 1}d{d + 1}", ha="center", va="center",
                    fontsize=7)
        ax.text(-0.2, 0.5, "MCX" if mode == "mcx" else "redbirdpy",
                ha="right", va="center", fontsize=8)
    a1.text(6.1, 0.5, r"$s\,N_d + d$", va="center", fontsize=8)
    a2.text(6.1, 0.5, r"$d\,N_s + s$", va="center", fontsize=8)
    fig.tight_layout()
    save(fig, "mr_ordre.png")


# --- Chapitre 2 : CW ---------------------------------------------------------------

def cw_profondeur():
    """Same point of comparison: z = 0 versus z = l_tr; domain size."""
    p, g = D["cw_petit"], D["cw_grand"]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 2.7))
    x = np.array(p["x"])
    m = x > 0
    a1.semilogy(x[m], np.array(p["phi_z0"])[m], color=BLUE, label=r"FEM, $z = 0$")
    a1.semilogy(x[m], np.array(p["phi_z1"])[m], color=ORANGE, label=r"FEM, $z = \ell_{tr}$")
    a1.semilogy(x[m], semi_inf(x[m], 0.0), "--", color=BLUE, lw=0.8,
                label=r"$\Phi_{\infty/2}(z = 0)$")
    a1.semilogy(x[m], semi_inf(x[m], LTR), "--", color=ORANGE, lw=0.8,
                label=r"$\Phi_{\infty/2}(z = \ell_{tr})$")
    a1.set_xlabel(r"$\rho$ (mm)")
    a1.set_ylabel(r"$\phi$ (mm$^{-2}$)")
    a1.set_xlim(0, 24)
    a1.legend(frameon=False)
    r = np.array(p["rho_det"])
    for dat, col, lab in ((p, GREEN, r"$50\times50\times25$"),
                          (g, PURPLE, r"$70\times70\times35$")):
        a2.plot(r, np.array(dat["det"]) / semi_inf(r, LTR), "o-", ms=3, color=col,
                label=lab)
    a2.plot(r, np.array(p["det"]) / semi_inf(r, 0.0), "s--", ms=3, color=GREY,
            label=r"$50\times50\times25$, $\Phi(z=0)$")
    a2.axhline(1, color="k", lw=0.5)
    a2.set_xlabel(r"$\rho$ (mm)")
    a2.set_ylabel(r"$\phi_{FEM} / \Phi_{\infty/2}$")
    a2.legend(frameon=False)
    fig.tight_layout()
    save(fig, "mr_cw_profondeur.png")


def cw_profil():
    """MC fluence near the source versus diffusion."""
    mc = D["mc"]
    z = np.array(mc["flu_z"])
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 2.7))
    a1.semilogy(z, mc["flu_axe"], ".", color="k", ms=3, label="MC")
    zz = np.linspace(0.05, 30, 400)
    a1.semilogy(zz, semi_inf(0.25, zz), color=ORANGE, label=r"$\Phi_{\infty/2}$")
    pa = D["cw_petit"]
    a1.semilogy(pa["z_axe"], pa["phi_axe"], "--", color=BLUE, label="FEM")
    for k in (1, 2, 3):
        a1.axvline(k * LTR, color=GREY, lw=0.4, ls=":")
    a1.text(1.05 * LTR, 3e-5, r"$\ell_{tr}$", fontsize=7, color=GREY)
    a1.text(3.05 * LTR, 3e-5, r"$3\ell_{tr}$", fontsize=7, color=GREY)
    a1.set_xlabel(r"$z$ (mm), $\rho = 0$")
    a1.set_ylabel(r"$\phi$ (mm$^{-2}$)")
    a1.set_xlim(0, 25)
    a1.legend(frameon=False)
    rr = np.array(mc["flu_rho"])
    ratio = np.array(mc["flu_surf"]) / semi_inf(rr, 0.75)
    a2.plot(rr, ratio, ".", color="k", ms=3, label=r"MC$/\Phi_{\infty/2}$, $z = 0.75$ mm")
    a2.axhline(1, color="k", lw=0.5)
    a2.set_ylim(0, 2)
    a2.set_xlim(0, 28)
    a2.set_xlabel(r"$\rho$ (mm)")
    a2.set_ylabel("MC / diff.")
    a2.legend(frameon=False)
    fig.tight_layout()
    save(fig, "mr_cw_profil.png")


def reflectance():
    """MC diffuse reflectance versus Kienle and phi/(2A)."""
    mc = D["mc"]
    rho = np.array(mc["rho"])
    A = (1 + REFF) / (1 - REFF)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 2.7))
    for (k, v), col in zip(mc["R"].items(), (BLUE, ORANGE, GREEN)):
        mua = float(k)
        a1.errorbar(rho, v["R"], yerr=v["err"], fmt=".", ms=3, color=col,
                    label=rf"MC, $\mu_a = {mua:g}$")
        a1.semilogy(rho, v["kienle"], color=col, lw=0.8)
        a2.plot(rho, np.array(v["R"]) / np.array(v["kienle"]), ".-", ms=3, color=col,
                lw=0.6, label=rf"$\mu_a = {mua:g}$")
    v = mc["R"][str(MUA)]
    a2.plot(rho, np.array(v["R"]) / (semi_inf(rho, 0.0) / (2 * A)), "s", ms=2.5,
            color=GREY, mfc="none", label=r"$\phi(0)/(2A)$")
    a1.set_yscale("log")
    a1.set_xlabel(r"$\rho$ (mm)")
    a1.set_ylabel(r"$R$ (mm$^{-2}$)")
    a1.legend(frameon=False)
    a2.axhline(1, color="k", lw=0.5)
    a2.set_ylim(0.6, 1.4)
    a2.set_xlabel(r"$\rho$ (mm)")
    a2.set_ylabel(r"$R_{MC} / R_{diff}$")
    a2.legend(frameon=False, ncol=2)
    fig.tight_layout()
    save(fig, "mr_reflectance.png")


# --- Chapitre 3 : temps et fréquence -----------------------------------------------

def tpsf():
    """Time-resolved reflectance; signal lost beyond a time cut-off."""
    mc = D["mc"]
    tb = np.array(mc["tb"])
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 2.7))
    v = 299792458000.0 / N_IN
    t = np.linspace(20e-12, 6e-9, 600)
    Dd = DIFF
    for (r0, y), col in zip(mc["tpsf"].items(), (BLUE, ORANGE)):
        y = np.array(y)
        a1.plot(tb * 1e9, y / y.max(), ".", ms=2.5, color=col,
                label=rf"MC, $\rho = {float(r0):g}$ mm")
        # flux de Kienle résolu en temps (dérivée normale), normalisé
        z0 = LTR
        r1 = float(r0) ** 2 + z0 ** 2
        r2 = float(r0) ** 2 + (z0 + 2 * ZB) ** 2
        R = (4 * np.pi * Dd * v) ** -1.5 * t ** -2.5 * np.exp(-MUA * v * t) * (
            z0 * np.exp(-r1 / (4 * Dd * v * t))
            + (z0 + 2 * ZB) * np.exp(-r2 / (4 * Dd * v * t))) / 2
        a1.plot(t * 1e9, R / R.max(), color=col, lw=0.9)
    a1.set_xlabel(r"$t$ (ns)")
    a1.set_ylabel(r"$R(t)/R_{max}$")
    a1.set_xlim(0, 4)
    a1.legend(frameon=False)
    T = np.array(mc["coupure_T"]) * 1e9
    for (k, y), col in zip(mc["coupure"].items(), (PURPLE, GREEN, RED)):
        a2.semilogy(T, y, color=col, label=rf"$\mu_a = {float(k):g}$")
    a2.axvline(5, color=GREY, lw=0.6, ls="--")
    a2.text(5.15, 0.3, r"$t_{end} = 5$ ns", fontsize=7, color=GREY)
    a2.set_xlabel(r"$t_{end}$ (ns)")
    a2.set_ylabel(r"$\int_{t_{end}}^\infty R\,dt \,/ \int_0^\infty R\,dt$")
    a2.set_ylim(1e-4, 1)
    a2.legend(frameon=False, title=r"$\rho = 20$ mm")
    fig.tight_layout()
    save(fig, "mr_tpsf.png")


def fd():
    """Frequency domain at 100 MHz: amplitude and phase versus distance."""
    mc, rb_ = D["mc"]["fd"], D["fd_rb"]
    r = np.array(mc["rho"])
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 2.6))
    lm = np.log(r ** 2 * np.array(mc["amp"]))
    lr = np.log(r ** 2 * np.array(rb_["amp"]))
    a1.plot(r, lm - lm[0], "o", ms=3, color="k", label="MC")
    a1.plot(r, lr - lr[0], "-", color=BLUE, label="FEM")
    a1.set_xlabel(r"$\rho$ (mm)")
    a1.set_ylabel(r"$\ln(\rho^2 |\tilde{\phi}|) - \ln(\rho_0^2 |\tilde{\phi}_0|)$")
    a1.legend(frameon=False)
    a2.plot(r, np.degrees(mc["phase"]), "o", ms=3, color="k", label="MC")
    a2.plot(r, np.degrees(rb_["phase"]), "-", color=BLUE, label="FEM")
    a2.set_xlabel(r"$\rho$ (mm)")
    a2.set_ylabel(r"$\varphi$ (°)")
    a2.legend(frameon=False)
    fig.tight_layout()
    save(fig, "mr_fd.png")


# --- Chapitre 5 : jacobiens ----------------------------------------------------------

def jacobien():
    """Sensitivity (relative mua Jacobian density) for rho = 15 mm."""
    mc, rbj = D["mc"]["jac"], D["jac_rb"]
    J = -np.array(mc["dens"])  # positif pour l'affichage
    nx, nz = J.shape
    xe = mc["x0"] + mc["dx"] * np.arange(nx + 1)
    ze = mc["dz"] * np.arange(nz + 1)
    x, z, dens = (np.array(rbj[k]) for k in ("x", "z", "dens"))
    m = (x >= xe[0]) & (x <= xe[-1]) & (z <= ze[-1])
    xu, zu = np.unique(x[m]), np.unique(z[m])
    G = np.full((len(xu), len(zu)), np.nan)
    G[np.searchsorted(xu, x[m]), np.searchsorted(zu, z[m])] = -dens[m]
    norm = LogNorm(3e-4, 0.3)
    fig, axs = plt.subplots(1, 3, figsize=(7.4, 2.3),
                            gridspec_kw={"width_ratios": [1, 1, 0.8]})
    im = axs[0].pcolormesh(xe, ze, np.clip(J.T, 1e-7, None), norm=norm, cmap="magma_r")
    axs[1].pcolormesh(xu, zu, np.clip(G.T, 1e-7, None), norm=norm, cmap="magma_r",
                      shading="nearest")
    for ax, t in zip(axs[:2], ("MC", "FEM")):
        ax.set_ylim(ze[-1], 0)
        ax.set_xlabel(r"$x$ (mm)")
        ax.set_title(t)
        ax.plot([0, 15], [0, 0], "v", color=GREEN, ms=4, clip_on=False)
    axs[0].set_ylabel(r"$z$ (mm)")
    fig.colorbar(im, ax=axs[:2], label=r"$-\partial \ln M/\partial \mu_a$ (mm$^{-2}$)",
                 shrink=0.85)
    ix = np.argmin(abs(0.5 * (xe[1:] + xe[:-1]) - 7.5))
    axs[2].semilogy(0.5 * (ze[1:] + ze[:-1]), J[ix], ".", ms=3, color="k", label="MC")
    jx = np.argmin(abs(xu - 7.5))
    axs[2].semilogy(zu, G[jx], color=BLUE, label="FEM")
    axs[2].set_xlabel(r"$z$ (mm), $x = 7.5$ mm")
    axs[2].legend(frameon=False)
    save(fig, "mr_jacobien.png")


if __name__ == "__main__":
    for f in (modeles, grille, detecteurs, ordre, cw_profondeur, cw_profil,
              reflectance, tpsf, fd, jacobien):
        f()
