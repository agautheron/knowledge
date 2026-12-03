"""Schémas électriques des TD et TP de Capteurs et instrumentation.

Nécessite schemdraw (pip install schemdraw). Lancer depuis ce dossier :
``python circuits.py`` ; les images sont écrites à côté du script.
"""
import os
import schemdraw
import schemdraw.elements as elm

here = os.path.dirname(os.path.abspath(__file__))
schemdraw.config(fontsize=12, lw=1.2)


def save(d, name):
    d.save(os.path.join(here, name), dpi=150, transparent=False)


def bridge(tl, bl, tr, br, source="E", out="V", width=4.0, height=6.0,
           left_label=None, source_kind="battery"):
    """Pont à deux branches verticales alimenté par la gauche.

    tl, bl, tr, br : (élément, étiquette) des quatre bras (haut/bas, gauche/droite).
    La tension de sortie est prise entre les milieux des deux branches.
    """
    d = schemdraw.Drawing(show=False)
    d.config(unit=height / 2)
    xs = -2.5
    # alimentation
    if source_kind == "battery":
        src = elm.BatteryCell().up().at((xs, 0)).toy(height).label(source, loc="bottom")
    elif source_kind == "current":
        src = elm.SourceI().up().at((xs, 0)).toy(height).label(source, loc="bottom")
    else:
        src = elm.SourceSin().up().at((xs, 0)).toy(height).label(source, loc="bottom")
    d += src
    d += elm.Line().at((xs, height)).to((width, height))
    d += elm.Line().at((xs, 0)).to((width, 0))
    mids = []
    for x, (top, bot) in ((0, (tl, bl)), (width, (tr, br))):
        e1, l1 = top
        e2, l2 = bot
        d += e1().down().at((x, height)).to((x, height / 2)).label(l1, loc="bottom" if x else "top")
        d += e2().down().at((x, height / 2)).to((x, 0)).label(l2, loc="bottom" if x else "top")
        d += elm.Dot().at((x, height / 2))
        mids.append((x, height / 2))
    d += elm.Label().at((width / 2, height / 2 + 0.4)).label(out)
    d += elm.Line(arrow="->").at((width - 0.3, height / 2)).to((0.3, height / 2)).color("#d62728").linewidth(0.8)
    return d


R = elm.Resistor
Rv = elm.ResistorVar
Isrc = elm.SourceI
C = elm.Capacitor

# TD1 et TD5 : capteur intégré (source de courant) dans un montage différentiel
for name, rprime in (("td1_montage.png", "R'"), ("td5_montage.png", "R'")):
    d = bridge((Isrc, "$I(\\theta)$"), (R, "R"), (R, rprime), (R, "R"))
    save(d, name)

# TD2 : pont de Wheatstone avec thermistance
d = bridge((R, "R"), (elm.Thermistor, "$R_c$"), (R, "R"), (Rv, "R'"))
save(d, "td2_pont.png")

# TD3 : pont de jauges alimenté en courant
d = bridge((R, "$R_L$"), (R, "$R_T$"), (R, "$R_T$"), (R, "$R_L$"),
           source="$I_0$", out="$V_m$", source_kind="current")
save(d, "td3_pont.png")

# TD4 : pont de Sauty
d = bridge((C, "$C_1$"), (C, "$C_2$"), (R, "R"), (R, "R"),
           source="e", out="$V_m$", source_kind="sin")
save(d, "td4_sauty.png")

# TP2 et TP4 : pont de Wheatstone complet R1..R4
d = bridge((R, "$R_1$"), (R, "$R_2$"), (R, "$R_3$"), (R, "$R_4$"), out="$V_m$")
save(d, "tp2_pont.png")

# TP3 : thermistance linéarisée par une résistance parallèle
with schemdraw.Drawing(show=False) as d:
    d += elm.Line().right(1)
    d += (top := elm.Dot())
    d += elm.Line().up(1)
    d += elm.Thermistor().right(3).label("$R_c(\\theta)$")
    d += elm.Line().down(1)
    d += (rt := elm.Dot())
    d += elm.Line().at(top.center).down(1)
    d += elm.Resistor().right(3).label("R", loc="bottom")
    d += elm.Line().up(1)
    d += elm.Line().at(rt.center).right(1)
    d += elm.Gap().at((0, -2)).to((6, -2)).label(["", "$R_l = R_c \\,/\\!/\\, R$", ""])
    save(d, "tp3_linearisation.png")

# TP1 : pont diviseur (la place de la résistance d'ajustage est à trouver)
with schemdraw.Drawing(show=False) as d:
    d += elm.BatteryCell().up().at((0, 0)).toy(6).label("E", loc="bottom")
    d += elm.Line().at((0, 6)).to((3, 6))
    d += elm.Resistor().down().at((3, 6)).toy(3).label("$R_2$")
    d += elm.Dot().at((3, 3))
    d += elm.Resistor().down().at((3, 3)).toy(0).label("$R_1$")
    d += elm.Line().at((3, 0)).to((0, 0))
    d += elm.Line().at((3, 3)).to((5, 3))
    d += elm.Line().at((3, 0)).to((5, 0))
    d += elm.Dot(open=True).at((5, 3))
    d += elm.Dot(open=True).at((5, 0))
    d += elm.Gap().at((5, 3)).to((5, 0)).label(["+", "V", "−"])
    save(d, "tp1_diviseur.png")

# TP1 et TP5 : mesure en 2 fils et en 4 fils
for name, four in (("tp_ohm_2fils.png", False), ("tp_ohm_4fils.png", True)):
    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5)
        # source de courant de l'ohmmètre
        d += elm.SourceI().up().at((0, 0)).label("$I$", loc="bottom")
        d += elm.Resistor().right().at((0, 2.5)).label("$R_f$")
        d += elm.Resistor().down().at((2.5, 2.5)).label("$R_x$", loc="bottom")
        d += elm.Resistor().left().at((2.5, 0)).label("$R_f$", loc="bottom")
        if four:
            # fils « sense » branchés directement aux bornes de Rx
            d += elm.Dot().at((2.5, 2.5))
            d += elm.Dot().at((2.5, 0))
            d += elm.Resistor().right().at((2.5, 2.5)).label("$R_f$")
            d += elm.Resistor().right().at((2.5, 0)).label("$R_f$", loc="bottom")
            d += elm.MeterV().down().at((5, 2.5)).to((5, 0))
        else:
            d += elm.Line().at((0, 2.5)).up(1)
            d += elm.Line().right(5.5)
            d += elm.MeterV().down().toy(-1)
            d += elm.Line().left(5.5)
            d += elm.Line().up(1)
        save(d, name)

# TP4 : compensation du décalage par résistances parallèles (en pointillés)
d = bridge((R, "$R_2$"), (R, "$R_1$"), (R, "$R_4$"), (R, "$R_3$"), out="V")
blue = "#1f77b4"
d += elm.Resistor().down().at((-1.3, 6)).toy(3).label("$R_{P2}$", loc="top").color(blue).linestyle("--")
d += elm.Line().at((-1.3, 3)).to((0, 3)).color(blue).linestyle("--")
d += elm.Resistor().down().at((1.3, 3)).toy(0).label("$R_{P1}$", loc="bottom").color(blue).linestyle("--")
d += elm.Line().at((1.3, 3)).to((0, 3)).color(blue).linestyle("--")
d += elm.Line().at((1.3, 0)).to((0, 0)).color(blue)
save(d, "tp4_compensation.png")

# TP5 : sonde Pt100 en série avec RX
with schemdraw.Drawing(show=False) as d:
    d.config(unit=3)
    d += elm.BatteryCell().up().label("E", loc="bottom")
    d += elm.Line().right(2)
    d += elm.Resistor().down().label("$R_X$").label("$V_X$", loc="bottom")
    d += elm.Thermistor().down().label("$R_{Pt}$").label("$V_C$", loc="bottom")
    d += elm.Line().left(2)
    d += elm.Line().up(3)
    save(d, "tp5_autoechauffement.png")
print("ok")
