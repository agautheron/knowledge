"""Schémas des TP d'électronique numérique.

Nécessite schemdraw (pip install schemdraw). Lancer depuis n'importe quel
dossier : ``python schemas.py`` ; les images sont écrites à côté du script.
"""
import os
import schemdraw
import schemdraw.elements as elm
import schemdraw.logic as logic

here = os.path.dirname(os.path.abspath(__file__))
schemdraw.config(fontsize=12, lw=1.2)


def save(d, name):
    d.save(os.path.join(here, name), dpi=150, transparent=False)


# TP initiation : commande d'une entrée de porte par interrupteur -------------
with schemdraw.Drawing(show=False) as d:
    d += elm.Vdd().at((0, 3)).label("$V_{cc}$")
    d += elm.Line().at((0, 3)).down(0.5)
    d += elm.Switch().down(1.5)
    d += (n := elm.Dot())
    d += elm.Resistor().down(2).label("R", loc="bottom")
    d += elm.Ground()
    d += elm.Line().at(n.center).right(2)
    d += elm.Dot(open=True).label("A", loc="right")
    save(d, "tp1_entree.png")

# Bascule RS asynchrone à portes NAND ------------------------------------------
with schemdraw.Drawing(show=False) as d:
    d.config(fontsize=12)
    d += (n1 := logic.Nand().at((3, 2)).anchor("in1"))
    d += (n2 := logic.Nand().at((3, -1)).anchor("in2"))
    d += logic.Not().at((0, n1.in1[1])).anchor("in1").label("S", loc="left")
    d += elm.Line().to(n1.in1)
    d += logic.Not().at((0, n2.in2[1])).anchor("in1").label("R", loc="left")
    d += elm.Line().to(n2.in2)
    d += elm.Line().at(n1.out).right(1.5).label("Q", loc="right")
    d += elm.Line().at(n2.out).right(1.5).label("Q'", loc="right")
    # rebouclages croisés : Q vers la 1re entrée de la porte du bas,
    # Q' vers la 2e entrée de la porte du haut
    qa, qb = n1.out[0] + 0.4, n2.out[0] + 0.9
    xa, xb = n2.in1[0] - 0.4, n1.in2[0] - 0.9
    d += elm.Dot().at((qa, n1.out[1]))
    d += elm.Line().at((qa, n1.out[1])).to((qa, n1.out[1] - 1.0))
    d += elm.Line().to((xa, n1.out[1] - 1.0))
    d += elm.Line().to((xa, n2.in1[1]))
    d += elm.Line().to(n2.in1)
    d += elm.Dot().at((qb, n2.out[1]))
    d += elm.Line().at((qb, n2.out[1])).to((qb, n2.out[1] + 1.0))
    d += elm.Line().to((xb, n2.out[1] + 1.0))
    d += elm.Line().to((xb, n1.in2[1]))
    d += elm.Line().to(n1.in2)
    save(d, "tp2_bascule_rs.png")

# Bascule D maître-esclave ----------------------------------------------------
with schemdraw.Drawing(show=False) as d:
    latch = dict(w=2, h=2.4, pins=[elm.IcPin(name="D", side="left", slot="2/2"),
                                   elm.IcPin(name="C", side="left", slot="1/2"),
                                   elm.IcPin(name="Q", side="right", slot="2/2")])
    d += (m := elm.Ic(**latch).at((0, 0)).label("1", loc="top"))
    d += (s := elm.Ic(**latch).at((4, 0)).label("2", loc="top"))
    d += elm.Line().at(m.D).left(3.6).label("D", loc="left")
    d += elm.Line().at(m.Q).to(s.D)
    d += elm.Line().at(s.Q).right(1).label("Q", loc="right")
    # horloge : inversée vers le premier verrou, directe vers le second
    yb = m.C[1] - 1.6
    d += elm.Line().at((-3.6, yb)).to((s.C[0] - 0.6, yb)).label("H", loc="left")
    d += elm.Dot().at((-3.0, yb))
    d += elm.Line().at((-3.0, yb)).to((-3.0, m.C[1]))
    d += elm.Line().at((-3.0, m.C[1])).right(0.2)
    d += (inv := logic.Not().right())
    d += elm.Line().at(inv.out).to(m.C)
    d += elm.Dot().at((s.C[0] - 0.6, yb))
    d += elm.Line().at((s.C[0] - 0.6, yb)).to((s.C[0] - 0.6, s.C[1]))
    d += elm.Line().to(s.C)
    save(d, "tp2_maitre_esclave.png")

# CNA à échelle R-2R ----------------------------------------------------------
with schemdraw.Drawing(show=False) as d:
    d.config(unit=2, fontsize=15)
    dx = 3.0
    y_top, y_p, y_bus = 0.0, -3.0, -6.5
    # terminaison 2R à gauche
    d += elm.Line().at((-1.5, y_top)).to((0, y_top))
    d += elm.Resistor().down().at((-1.5, y_top)).to((-1.5, y_p)).label("2R")
    d += elm.Line().at((-1.5, y_p)).to((-1.5, y_bus + 1))
    d += elm.Ground().at((-1.5, y_bus + 1))
    d += elm.Label().at((0, y_top + 0.4)).label("L")
    for k in range(4):
        x = k * dx
        d += elm.Dot().at((x, y_top))
        d += elm.Resistor().down().at((x, y_top)).to((x, y_p)).label("2R")
        d += elm.Dot().at((x, y_p))
        if k == 0:
            d += elm.Label().at((x - 0.35, y_p)).label("P")
        d += elm.Switch().down().at((x, y_p)).to((x, y_bus)).label(f"$a_{k}$", loc="bottom")
        d += elm.Line().at((x, y_p)).to((x + 1.2, y_p))
        d += elm.Resistor().down().at((x + 1.2, y_p)).to((x + 1.2, y_bus + 1.0)).label("R'", loc="bottom")
        d += elm.Ground().at((x + 1.2, y_bus + 1.0))
        if k < 3:
            d += elm.Resistor().right().at((x, y_top)).to((x + dx, y_top)).label("R")
    d += elm.Line().at((0, y_bus)).to((3 * dx + 2.5, y_bus))
    d += elm.Dot(open=True).at((3 * dx + 2.5, y_bus)).label("$V_{ref}$", loc="right")
    # amplificateur inverseur
    d += elm.Line().at((3 * dx, y_top)).to((3 * dx + 2, y_top))
    d += (op := elm.Opamp(leads=True).anchor("in1").at((3 * dx + 2, y_top)))
    d += elm.Line().at(op.in2).down(0.5)
    d += elm.Ground()
    d += elm.Line().at((3 * dx + 2, y_top)).up(1.5)
    d += elm.Resistor().right().to((op.out[0], y_top + 1.5)).label("2R")
    d += elm.Line().to(op.out)
    d += elm.Line().at(op.out).right(0.8)
    d += elm.Dot(open=True).label("$V_s$", loc="right")
    save(d, "tp4_cna_r2r.png")
print("ok")
