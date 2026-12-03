"""Figures du CM5 : organigramme et échantillonnage par inversion."""
import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import style  # noqa: F401
from mc import sample_hg

here = os.path.dirname(os.path.abspath(__file__))

# Organigramme ----------------------------------------------------------------
fig, ax = plt.subplots(figsize=(4.6, 5.0), layout="constrained")
boxes = {
    "launch": (0.5, 0.95, "Launch packet\n$W = 1 - R_{sp}$, at the surface"),
    "step": (0.5, 0.80, "Step size  $s = -\\ln\\xi / \\mu_t$"),
    "bound": (0.5, 0.65, "Boundary crossed?"),
    "move": (0.5, 0.50, "Move by $s$"),
    "absorb": (0.5, 0.37, "Absorb  $\\Delta W = W\\,\\mu_a/\\mu_t$\nscore $A(\\mathbf{r})$"),
    "scatter": (0.5, 0.23, "Scatter: $\\cos\\theta$ (HG), $\\psi = 2\\pi\\xi$"),
    "small": (0.5, 0.10, "$W < W_{th}$?"),
    "fresnel": (0.87, 0.65, "Fresnel: reflect or\nexit (score $R$, $T$)"),
    "roul": (0.87, 0.10, "Roulette: survive\n($W \\times m$) or die"),
    "end": (0.87, -0.04, "Next packet"),
}
for key, (x, y, txt) in boxes.items():
    diamond = key in ("bound", "small")
    ax.add_patch(FancyBboxPatch((x - 0.17, y - 0.04), 0.34, 0.08,
                                boxstyle="round,pad=0.01,rounding_size=0.03" if not diamond
                                else "round4,pad=0.01",
                                fc="#fde3c8" if diamond else "#dbe9f6", ec="0.3", lw=0.6))
    ax.text(x, y, txt, ha="center", va="center", fontsize=6.3)


def link(a, b, txt="", dx=0.0, style="-|>", side="v"):
    xa, ya, _ = boxes[a]
    xb, yb, _ = boxes[b]
    if side == "v":
        p, q = (xa + dx, ya - 0.04), (xb + dx, yb + 0.04)
    else:
        p, q = (xa + 0.17, ya), (xb - 0.17, yb)
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=7, lw=0.7, color="0.2"))
    if txt:
        ax.text((p[0] + q[0]) / 2 + 0.015, (p[1] + q[1]) / 2 + 0.01, txt, fontsize=6, color="0.3")


link("launch", "step")
link("step", "bound")
link("bound", "move", "no")
link("move", "absorb")
link("absorb", "scatter")
link("scatter", "small")
link("bound", "fresnel", "yes", side="h")
link("small", "roul", "yes", side="h")
link("roul", "end", "dies")
# boucles de retour vers le tirage du pas
ax.add_patch(FancyArrowPatch((0.33, 0.10), (0.33, 0.80), connectionstyle="bar,fraction=-0.25",
                             arrowstyle="-|>", mutation_scale=7, lw=0.7, color="0.2"))
ax.text(0.17, 0.45, "no", fontsize=6, color="0.3")


def elbow(points, ls="-"):
    """Ligne coudée terminée par une flèche."""
    xs, ys = zip(*points)
    ax.plot(xs[:-1], ys[:-1], color="0.2", lw=0.7, ls=ls)
    ax.add_patch(FancyArrowPatch(points[-2], points[-1], arrowstyle="-|>",
                                 mutation_scale=7, lw=0.7, color="0.2", ls=ls))


elbow([(0.87, 0.69), (0.87, 0.80), (0.67, 0.80)])
ax.text(0.72, 0.815, "reflected", fontsize=6, color="0.3")
elbow([(1.04, 0.65), (1.07, 0.65), (1.07, -0.04), (1.04, -0.04)])
ax.text(1.08, 0.30, "exits", fontsize=6, color="0.3", rotation=90)
elbow([(0.87, 0.14), (0.87, 0.22), (1.11, 0.22), (1.11, 0.86), (0.67, 0.86)], ls="--")
ax.text(1.125, 0.45, "survives", fontsize=6, color="0.3", rotation=90, ha="left")
ax.set_xlim(0.0, 1.17)
ax.set_ylim(-0.1, 1.0)
ax.axis("off")
fig.savefig(os.path.join(here, "cm05_flowchart.png"))

# Échantillonnage par inversion -----------------------------------------------
rng = np.random.default_rng(0)
mut = 1.0
fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.2), layout="constrained")
s = np.linspace(0, 5, 300)
ax = axs[0]
ax.plot(s, 1 - np.exp(-mut * s), "k")
for xi in (0.3, 0.75):
    sx = -np.log(1 - xi) / mut
    ax.annotate("", xy=(sx, xi), xytext=(0, xi),
                arrowprops=dict(arrowstyle="-|>", color="tab:red", lw=0.7))
    ax.annotate("", xy=(sx, 0), xytext=(sx, xi),
                arrowprops=dict(arrowstyle="-|>", color="tab:red", lw=0.7))
    ax.text(0.1, xi + 0.03, f"$\\xi$ = {xi}", fontsize=6, color="tab:red")
ax.set_xlabel("Step $s$ ($1/\\mu_t$)")
ax.set_ylabel("$F(s) = 1 - e^{-\\mu_t s}$")
ax.set_title("Inversion of the CDF")
ax.set_ylim(0, 1.02)
ax.set_xlim(0, 5)

ax = axs[1]
samples = -np.log(rng.random(100_000)) / mut
ax.hist(samples, bins=60, range=(0, 6), density=True, color="0.75")
ax.plot(s, mut * np.exp(-mut * s), "tab:red", label="$\\mu_t e^{-\\mu_t s}$")
ax.set_xlabel("Step $s$ ($1/\\mu_t$)")
ax.set_ylabel("Probability density")
ax.set_title("$s = -\\ln\\xi/\\mu_t$, $10^5$ draws")
ax.legend()

ax = axs[2]
mu = np.linspace(-1, 1, 400)
for g, col in ((0.5, "tab:blue"), (0.9, "tab:orange")):
    c = sample_hg(g, rng.random(100_000))
    ax.hist(c, bins=80, range=(-1, 1), density=True, color=col, alpha=0.35)
    pdf = 0.5 * (1 - g**2) / (1 + g**2 - 2 * g * mu) ** 1.5
    ax.semilogy(mu, pdf, color=col, label=f"g = {g}")
ax.set_ylim(1e-2, 30)
ax.set_xlabel("$\\cos\\theta$")
ax.set_ylabel("Probability density")
ax.set_title("Henyey-Greenstein sampling")
ax.legend(loc="upper left")
fig.savefig(os.path.join(here, "cm05_sampling.png"))
