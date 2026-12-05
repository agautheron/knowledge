"""Calibration en puissance d'un laser : courbe consigne -> puissance.

    python3 puissance_laser.py                     # données simulées
    python3 puissance_laser.py balayage.csv [stabilite.csv]

balayage.csv : une ligne par lecture du puissance-mètre, colonnes
    consigne, sens, P_mW       (sens = +1 en montée, -1 en descente)
stabilite.csv : colonnes t_s, P_mW (consigne fixe, après la mise en chauffe).

Le script :
1. moyenne les N lectures de chaque consigne, dans chaque sens, et donne
   leur écart-type (répétabilité) ;
2. mesure l'hystérésis (montée - descente) ;
3. ajuste juste au-dessus du seuil (10 à 50 % de Pmax) la droite
   P = eta (x - x_th), puis calcule l'écart à cette droite sur toute la gamme ;
4. inverse la courbe (interpolation monotone) pour trouver la consigne
   qui donne une puissance visée ;
5. calcule la dérive et l'écart-type d'Allan de la série de stabilité ;
6. assemble le bilan d'incertitude sur P.
"""
import sys

import numpy as np

# Incertitudes types relatives (k = 1) du puissance-mètre : à remplacer par
# celles de votre certificat d'étalonnage et de la notice.
U_ETALONNAGE = 0.025       # étalonnage du capteur (ex. 5 % à k = 2)
U_LONGUEUR_ONDE = 0.01     # réglage de la longueur d'onde du capteur
U_LINEARITE = 0.005        # linéarité du capteur sur la gamme


def moyennes(consigne, sens, P):
    """Moyenne et écart-type par consigne et par sens."""
    out = {}
    for s in (+1, -1):
        m = sens == s
        x = np.unique(consigne[m])
        moy = np.array([P[m & (consigne == v)].mean() for v in x])
        et = np.array([P[m & (consigne == v)].std(ddof=1) for v in x])
        n = np.array([np.sum(m & (consigne == v)) for v in x])
        out[s] = (x, moy, et, n)
    return out


def ajuste_seuil(x, P, bas=0.1, haut=0.5):
    """Droite P = eta (x - x_th) sur les points entre bas et haut * Pmax.

    Au-delà de haut * Pmax, l'échauffement courbe souvent la caractéristique
    (saturation thermique) : l'inclure biaiserait le seuil. Les résidus sont
    rendus sur TOUS les points au-dessus de bas * Pmax pour montrer l'écart
    à la linéarité.
    """
    m = (P > bas * P.max()) & (P < haut * P.max())
    eta, b = np.polyfit(x[m], P[m], 1)
    a = P > bas * P.max()
    res = P[a] - (eta * x[a] + b)
    return eta, -b / eta, a, res


def consigne_pour(Pvise, x, P):
    """Consigne qui donne Pvise (courbe de montée, supposée croissante)."""
    if np.any(np.diff(P) <= 0):
        raise ValueError("courbe non monotone : réduire la gamme")
    return np.interp(Pvise, P, x)


def allan(y, m_list):
    """Écart-type d'Allan pour des moyennes de m points consécutifs."""
    out = []
    for m in m_list:
        k = len(y) // m
        a = y[:k * m].reshape(k, m).mean(1)
        out.append(np.sqrt(0.5 * np.mean(np.diff(a) ** 2)))
    return np.array(out)


def bilan(Pm, u_rep_rel, u_zero, u_stab_rel):
    """Incertitude type composée sur une puissance moyenne Pm (mW)."""
    termes = {
        "étalonnage du capteur": U_ETALONNAGE * Pm,
        "réglage de longueur d'onde": U_LONGUEUR_ONDE * Pm,
        "linéarité du capteur": U_LINEARITE * Pm,
        "répétabilité (N lectures)": u_rep_rel * Pm,
        "zéro et dérive du zéro": u_zero,
        "stabilité du laser": u_stab_rel * Pm,
    }
    uc = np.sqrt(sum(v ** 2 for v in termes.values()))
    return termes, uc


def simule(seed=2):
    """Diode laser : seuil 30 mA, 0.80 mW/mA, saturation thermique douce."""
    rng = np.random.default_rng(seed)
    x = np.arange(0, 121, 5.0)                          # consigne en mA
    lignes = []
    for s, xs in ((+1, x), (-1, x[::-1])):
        for v in xs:
            vrai = 0.8 * (v - 30) * (1 - 0.0012 * (v - 30)) if v > 30 \
                else 0.004 * v                           # émission spontanée
            vrai *= 1 + 0.004 * (s < 0)                  # léger effet thermique
            for _ in range(10):
                lignes.append((v, s, vrai * (1 + 0.003 * rng.standard_normal())
                               + 0.002 * rng.standard_normal()))
    bal = np.array(lignes)
    t = np.arange(0, 3600, 1.0)
    derive = 50.0 * (1 + 0.004 * t / 3600)              # 0.4 %/h
    sta = np.c_[t, derive * (1 + 0.002 * rng.standard_normal(t.size))
                + 0.05 * np.cumsum(rng.standard_normal(t.size)) / 60]
    return bal, sta


if __name__ == "__main__":
    if len(sys.argv) >= 2:
        bal = np.loadtxt(sys.argv[1], delimiter=",", skiprows=1)
        sta = (np.loadtxt(sys.argv[2], delimiter=",", skiprows=1)
               if len(sys.argv) > 2 else None)
    else:
        bal, sta = simule()
    consigne, sens, P = bal.T
    g = moyennes(consigne, sens, P)
    x, Pu, su, n = g[+1]
    xd, Pd, _, _ = g[-1]
    Pd = np.interp(x, xd, Pd)
    eta, xth, m, res = ajuste_seuil(x, Pu)
    print(f"seuil x_th = {xth:.2f}, pente eta = {eta:.4f} mW/unité de consigne")
    print(f"écart à la droite : max {abs(res).max():.3f} mW "
          f"({100 * abs(res).max() / Pu.max():.2f} % de Pmax)")
    hyst = 100 * np.max(abs(Pu - Pd)[m] / Pu[m])
    print(f"hystérésis montée/descente : max {hyst:.2f} %")
    rep = np.median((su / np.sqrt(n) / Pu)[m])
    print(f"répétabilité (écart-type de la moyenne) : {100 * rep:.3f} %")
    Pvise = 0.5 * Pu.max()
    print(f"consigne pour {Pvise:.1f} mW : {consigne_pour(Pvise, x, Pu):.2f}")
    stab = 0.0
    if sta is not None:
        t, Ps = sta.T
        dt = np.median(np.diff(t))
        pente = np.polyfit(t / 3600, Ps, 1)[0]
        print(f"dérive : {100 * pente / Ps.mean():+.2f} %/h")
        tau = np.array([1, 10, 60, 300, 600])
        ad = allan(Ps, (tau / dt).astype(int)) / Ps.mean()
        for ti, a in zip(tau, ad):
            print(f"  Allan, tau = {ti:4d} s : {100 * a:.3f} %")
        stab = ad[tau == 60][0]                         # mesure de ~1 min
    termes, uc = bilan(Pvise, rep, 0.003, stab)
    print(f"\nbilan d'incertitude à {Pvise:.1f} mW (k = 1) :")
    for k, v in termes.items():
        print(f"  {k:30s} {v:.3f} mW")
    print(f"  {'incertitude composée':30s} {uc:.3f} mW ({100 * uc / Pvise:.1f} %)")
    print(f"  incertitude élargie (k = 2)    {2 * uc:.3f} mW "
          f"({200 * uc / Pvise:.1f} %)")
