"""Caractérisation du bruit d'une caméra, inspirée de la norme EMVA 1288.

Le script attend, pour chaque niveau d'éclairement (ou chaque temps de
pose), DEUX images éclairées et DEUX images d'obscurité acquises dans les
mêmes conditions, ainsi que le nombre moyen de photons par pixel mu_p
(calculé à partir de l'éclairement mesuré au wattmètre, voir le protocole).

Sans argument, il s'exécute sur une caméra simulée, ce qui permet de
vérifier l'analyse avant de l'appliquer à de vraies images.

Usage : python emva_analyse.py
"""
import numpy as np
import matplotlib.pyplot as plt

H, C = 6.626e-34, 2.998e8


def photons_par_pixel(E, A_pix, t_exp, lam):
    """Nombre moyen de photons par pixel (E en W/m², A en m², t en s, lam en m)."""
    return E * A_pix * t_exp * lam / (H * C)


def moyenne_variance(img_a, img_b):
    """Moyenne spatiale et variance temporelle à partir d'une paire d'images.

    La variance de la différence élimine le bruit spatial fixe (DSNU, PRNU) :
    var(a - b) = 2 * sigma_t^2.
    """
    a = img_a.astype(float)
    b = img_b.astype(float)
    mu = 0.5 * (a.mean() + b.mean())
    var = 0.5 * np.mean((a - b) ** 2) - 0.25 * (a.mean() - b.mean()) ** 2
    return mu, var


def courbe_transfert(paires_eclairees, paires_obscurite):
    """Courbe de transfert photonique : signal et variance corrigés de l'obscurité."""
    mu_y, var_y, mu_d, var_d = [], [], [], []
    for (a, b), (da, db) in zip(paires_eclairees, paires_obscurite):
        m, v = moyenne_variance(a, b)
        md, vd = moyenne_variance(da, db)
        mu_y.append(m)
        var_y.append(v)
        mu_d.append(md)
        var_d.append(vd)
    return tuple(np.array(x) for x in (mu_y, var_y, mu_d, var_d))


def ajuste_gain(mu_y, var_y, mu_d, var_d, borne=0.7):
    """Gain K (DN/e-) : pente de la variance en fonction du signal.

    On n'ajuste que la zone linéaire, entre 0 et `borne` fois le signal de
    saturation (le maximum de la variance).
    """
    s = mu_y - mu_d
    v = var_y - var_d
    i_sat = np.argmax(v)
    zone = (s > 0) & (s <= borne * s[i_sat])
    K, b = np.polyfit(s[zone], v[zone], 1)
    return K, zone, s[i_sat]


def analyse(mu_p, paires_eclairees, paires_obscurite, n_bits=12, trace=True):
    mu_y, var_y, mu_d, var_d = courbe_transfert(paires_eclairees,
                                                paires_obscurite)
    K, zone, s_sat = ajuste_gain(mu_y, var_y, mu_d, var_d)
    # rendement quantique : pente du signal en fonction des photons
    pente = np.polyfit(mu_p[zone], (mu_y - mu_d)[zone], 1)[0]
    eta = pente / K
    # bruit d'obscurité (lecture + courant d'obscurité), en électrons
    sigma_d = np.sqrt(max(np.median(var_d) - 1 / 12, 0)) / K
    mu_e_sat = s_sat / K
    snr = (mu_y - mu_d) / np.sqrt(var_y)
    res = {"K": K, "eta": eta, "sigma_d": sigma_d, "mu_e_sat": mu_e_sat,
           "dynamique_dB": 20 * np.log10(mu_e_sat / sigma_d),
           "seuil_photons": sigma_d / eta}
    for k, v in res.items():
        print(f"{k:>14s} = {v:.4g}")
    if trace:
        fig, axs = plt.subplots(1, 3, figsize=(11, 3.3))
        axs[0].plot(mu_p, mu_y - mu_d, "o", ms=3)
        axs[0].set(xlabel="mu_p (photons)", ylabel="mu_y - mu_y,d (DN)",
                   title="Sensibilité")
        axs[1].plot(mu_y - mu_d, var_y - var_d, "o", ms=3)
        x = np.linspace(0, s_sat, 50)
        axs[1].plot(x, K * x, "-", label=f"K = {K:.3f} DN/e-")
        axs[1].set(xlabel="mu_y - mu_y,d (DN)", ylabel="sigma_y^2 - sigma_y,d^2",
                   title="Courbe de transfert photonique")
        axs[1].legend()
        m = mu_p > 0
        axs[2].loglog(mu_p[m], snr[m], "o", ms=3, label="mesure")
        p = np.geomspace(mu_p[m].min(), mu_p.max(), 100)
        axs[2].loglog(p, eta * p / np.sqrt(sigma_d ** 2 + 1 / (12 * K ** 2)
                                           + eta * p), label="modèle")
        axs[2].set(xlabel="mu_p (photons)", ylabel="SNR", title="SNR")
        axs[2].legend()
        fig.tight_layout()
        plt.show()
    return res


def non_uniformites(pile_obscurite, pile_eclairee):
    """DSNU et PRNU à partir de piles d'images (N, ny, nx) moyennées.

    La moyenne temporelle de N images réduit le bruit temporel d'un facteur
    N ; on retire sa contribution résiduelle de la variance spatiale.
    """
    N = pile_obscurite.shape[0]
    d = pile_obscurite.astype(float)
    e = pile_eclairee.astype(float)
    md, me = d.mean(0), e.mean(0)
    vt_d = d.var(0, ddof=1).mean()
    vt_e = e.var(0, ddof=1).mean()
    s2_d = md.var() - vt_d / N
    s2_e = (me - md).var() - (vt_e + vt_d) / N
    dsnu = np.sqrt(max(s2_d, 0))  # DN
    prnu = np.sqrt(max(s2_e - s2_d, 0)) / (me - md).mean()
    print(f"DSNU = {dsnu:.3g} DN, PRNU = {100 * prnu:.3g} %")
    return dsnu, prnu


# ---------------------------------------------------------------------------
# Caméra simulée, pour tester l'analyse
# ---------------------------------------------------------------------------

def camera_simulee(mu_p, K=0.42, eta=0.55, sigma_d=7.0, mu_d=60.0, sat=4000,
                   prnu=0.008, dsnu=2.0, n=256, n_bits=12, seed=None):
    rng = np.random.default_rng(seed)
    g = 1 + prnu * np.random.default_rng(1).standard_normal((n, n))
    off = dsnu * np.random.default_rng(2).standard_normal((n, n))
    e = np.minimum(rng.poisson(eta * mu_p * g), sat).astype(float)
    y = K * (mu_d + off + e + sigma_d * rng.standard_normal((n, n)))
    return np.clip(np.round(y), 0, 2 ** n_bits - 1)


if __name__ == "__main__":
    mu_p = np.r_[0, np.geomspace(5, 1.5e4, 30)]
    ecl = [(camera_simulee(p, seed=2 * i), camera_simulee(p, seed=2 * i + 1))
           for i, p in enumerate(mu_p)]
    obs = [(camera_simulee(0, seed=1000 + 2 * i),
            camera_simulee(0, seed=1001 + 2 * i)) for i in range(len(mu_p))]
    analyse(mu_p, ecl, obs, trace=False)
    pile_d = np.stack([camera_simulee(0, seed=3000 + i) for i in range(32)])
    pile_e = np.stack([camera_simulee(3000, seed=4000 + i) for i in range(32)])
    non_uniformites(pile_d, pile_e)
