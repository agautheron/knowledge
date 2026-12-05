"""Calibration spectrale d'un spectromètre avec une lampe à raies Hg-Ar.

    python3 calib_spectrale.py                 # données simulées
    python3 calib_spectrale.py lampe.csv noir.csv [helium_neon.csv]

Fichiers : une colonne de comptes par pixel (spectre moyen), ou plusieurs
colonnes (plusieurs spectres, moyennés ici). Le script :

1. soustrait l'obscurité et le fond continu (médiane glissante), puis
   détecte les pics au-dessus de 10 fois le bruit ;
2. localise chaque pic au sous-pixel (interpolation gaussienne à 3 points)
   et mesure sa largeur à mi-hauteur ;
3. identifie les raies à l'aide de l'étalonnage nominal (celui du
   fabricant), en rejetant les pics saturés et les raies mélangées
   (une autre raie du catalogue à moins de 2 largeurs à mi-hauteur) ;
4. ajuste lambda(p) = c0 + c1 p + c2 p^2 + c3 p^3 et choisit le degré par
   validation croisée (on retire une raie, on la prédit) : le plus petit
   degré à moins de 10 % de la meilleure erreur de prédiction ;
5. contrôle le résultat sur une raie qui n'a pas servi (laser He-Ne).

Les longueurs d'onde sont celles mesurées dans l'AIR (tables NIST), comme
celles qu'affichent les spectromètres usuels.
"""
import sys

import numpy as np

# Raies Hg et Ar (nm, dans l'air). Les raies voisines de moins de ~2 nm
# forment des mélanges sur un spectromètre compact : elles sont gardées dans
# le catalogue pour pouvoir les REJETER.
RAIES = np.array([
    253.652, 296.728, 302.150, 313.155, 334.148, 365.015, 404.656, 407.783,
    435.833, 546.074, 576.960, 579.066,                                # Hg
    696.543, 706.722, 714.704, 727.294, 738.398, 750.387, 751.465, 763.511,
    772.376, 794.818, 800.616, 801.479, 810.369, 811.531, 826.452, 840.821,
    842.465, 852.144, 866.794, 912.297, 922.450])                      # Ar
HENE = 632.816  # laser He-Ne, dans l'air


def detecte_pics(y, seuil, saturation=None):
    """Indices des maxima locaux au-dessus de seuil ; drapeau de saturation."""
    i = np.where((y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:]) & (y[1:-1] > seuil))[0] + 1
    sat = np.zeros(len(i), bool) if saturation is None else y[i] >= 0.95 * saturation
    return i, sat


def centre_largeur(y, i):
    """Centre sous-pixel (gaussienne à 3 points) et largeur à mi-hauteur (pixels)."""
    a, b, c = np.log(np.maximum(y[i - 1:i + 2], 1e-9))
    centre = i + 0.5 * (a - c) / (a - 2 * b + c)
    demi = y[i] / 2
    g = i
    while g > 0 and y[g] > demi:
        g -= 1
    d = i
    while d < len(y) - 1 and y[d] > demi:
        d += 1
    # interpolation linéaire des deux flancs
    xg = g + (demi - y[g]) / (y[g + 1] - y[g])
    xd = d - 1 + (y[d - 1] - demi) / (y[d - 1] - y[d])
    return centre, xd - xg


def identifie(pix, fwhm_pix, coef_nominal, tol=3.0):
    """Associe chaque pic à une raie du catalogue ; NaN si rejeté."""
    lam0 = np.polyval(coef_nominal[::-1], pix)
    # 1) décalage global de l'étalonnage nominal (médiane des écarts)
    plus_proche = RAIES[np.argmin(abs(lam0[:, None] - RAIES[None, :]), 1)]
    dec = np.median((plus_proche - lam0)[abs(plus_proche - lam0) < tol])
    lam1 = lam0 + dec
    disp = np.polyval(np.polyder(coef_nominal[::-1]), pix)  # nm/pixel
    lam = np.full(len(pix), np.nan)
    for k, (l1, w) in enumerate(zip(lam1, fwhm_pix * disp)):
        d = abs(RAIES - l1)
        j = np.argmin(d)
        voisines = np.sum(abs(RAIES - RAIES[j]) < 2 * w) - 1
        if d[j] < max(0.5 * w, 0.3) and voisines == 0:
            lam[k] = RAIES[j]
    return lam


def ajuste(pix, lam, degre):
    c = np.polyfit(pix, lam, degre)
    return c[::-1], lam - np.polyval(c, pix)  # c0, c1, ... et résidus


def validation_croisee(pix, lam, degres=(1, 2, 3, 4)):
    """Écart quadratique moyen de prédiction en retirant une raie à la fois."""
    out = {}
    for n in degres:
        e = []
        for k in range(len(pix)):
            m = np.arange(len(pix)) != k
            c = np.polyfit(pix[m], lam[m], n)
            e.append(np.polyval(c, pix[k]) - lam[k])
        out[n] = float(np.sqrt(np.mean(np.square(e))))
    return out


def ligne_de_base(y, largeur=61):
    """Fond continu lent : médiane glissante sur ~5 fois la largeur des raies."""
    yp = np.pad(y, largeur // 2, mode="edge")
    return np.median(np.lib.stride_tricks.sliding_window_view(yp, largeur), 1)


def analyse(lampe, noir, coef_nominal, saturation=None, ctrl=None):
    y = lampe - noir
    y = y - ligne_de_base(y)
    bruit = 1.4826 * np.median(abs(np.diff(y) - np.median(np.diff(y)))) / np.sqrt(2)
    i, sat = detecte_pics(y, 10 * bruit, saturation)
    cl = np.array([centre_largeur(y, k) for k in i])
    pix, fwhm = cl[:, 0], cl[:, 1]
    lam = identifie(pix, fwhm, coef_nominal)
    lam[sat] = np.nan
    ok = ~np.isnan(lam)
    cv = validation_croisee(pix[ok], lam[ok])
    # plus petit degré dont l'erreur de prédiction est à moins de 10 % du minimum
    degre = min(n for n in cv if cv[n] <= 1.1 * min(cv.values()))
    coef, res = ajuste(pix[ok], lam[ok], degre)
    r = {"pix": pix, "fwhm_pix": fwhm, "lam": lam, "ok": ok, "sat": sat,
         "cv": cv, "degre": degre, "coef": coef, "residus": res, "bruit": bruit,
         "y": y}
    disp = np.polyval(np.polyder(coef[::-1]), pix[ok])
    r["fwhm_nm"] = fwhm[ok] * disp
    if ctrl is not None:
        yc = ctrl - noir
        k = int(np.argmax(yc))
        pc, _ = centre_largeur(yc, k)
        r["controle"] = float(np.polyval(coef[::-1], pc) - HENE)
    return r


def simule(seed=1):
    """Spectre Hg-Ar simulé sur 2048 pixels (spectromètre 190-990 nm)."""
    rng = np.random.default_rng(seed)
    p = np.arange(2048)
    vrai = np.array([190.0, 0.4302, -1.6e-5, -2.0e-9])
    nominal = vrai + np.array([1.2, -2e-4, 0, 0])       # EEPROM un peu fausse
    lam = np.polyval(vrai[::-1], p)
    I = dict(zip(RAIES, [3e3, 8e2, 5e2, 1.5e3, 3e2, 2.5e3, 6e3, 6e2, 1.5e4,
                         4.8e4, 4e3, 4.5e3, 3e3, 2.5e3, 5e2, 1.2e3, 2.5e3, 6e3,
                         4e3, 1.2e4, 4e3, 3e3, 4e3, 2.5e3, 5e3, 1.2e4, 4e3,
                         2.5e3, 6e3, 2e3, 8e2, 9e3, 3e3]))
    sig = 1.2 / 2.3548                                   # résolution 1.2 nm
    sat = 60000.0
    noir = 1500 + 3 * rng.standard_normal(2048)
    spec = sum(a * np.exp(-0.5 * ((lam - l) / sig) ** 2) for l, a in I.items())
    spec = spec + 0.002 * spec.max() * np.exp(-0.5 * ((lam - 600) / 200) ** 2)
    lampe = np.minimum(noir + spec + np.sqrt(spec / 2) * rng.standard_normal(2048)
                       + 8 * rng.standard_normal(2048), sat)
    ctrl = noir + 2e4 * np.exp(-0.5 * ((lam - HENE) / sig) ** 2) \
        + 8 * rng.standard_normal(2048)
    return lampe, noir, nominal, sat, ctrl, vrai


if __name__ == "__main__":
    if len(sys.argv) >= 3:
        lampe = np.loadtxt(sys.argv[1], delimiter=",", ndmin=2).mean(1)
        noir = np.loadtxt(sys.argv[2], delimiter=",", ndmin=2).mean(1)
        ctrl = (np.loadtxt(sys.argv[3], delimiter=",", ndmin=2).mean(1)
                if len(sys.argv) > 3 else None)
        nominal = np.array([float(v) for v in input(
            "coefficients nominaux c0 c1 c2 c3 : ").split()])
        r = analyse(lampe, noir, nominal, ctrl=ctrl)
    else:
        lampe, noir, nominal, sat, ctrl, vrai = simule()
        r = analyse(lampe, noir, nominal, sat, ctrl)
    print(f"pics détectés : {len(r['pix'])}, raies retenues : {r['ok'].sum()}, "
          f"saturés : {r['sat'].sum()}")
    print("validation croisée (nm) :", {k: round(v, 4) for k, v in r["cv"].items()})
    print("degré retenu :", r["degre"])
    print("coefficients c0..cn :", " ".join(f"{c:.6e}" for c in r["coef"]))
    print(f"résidus : écart quadratique moyen {1e3 * np.std(r['residus']):.1f} pm, "
          f"max {1e3 * abs(r['residus']).max():.1f} pm")
    print(f"résolution (FWHM) : {np.median(r['fwhm_nm']):.2f} nm "
          f"(de {r['fwhm_nm'].min():.2f} à {r['fwhm_nm'].max():.2f})")
    if "controle" in r:
        print(f"contrôle He-Ne : écart {1e3 * r['controle']:+.1f} pm")
