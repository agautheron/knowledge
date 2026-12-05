"""Bruit d'un spectromètre et incertitude sur une réflectance (ou transmittance).

Acquisitions nécessaires, au même temps d'intégration :
- N spectres d'obscurité (obturateur fermé)   -> D, tableau (N, n_pixels)
- N spectres de la référence (blanc, Spectralon) -> W
- N spectres de l'échantillon                   -> S

Le script calcule pour chaque pixel la réflectance
    R = (S - D) / (W - D) * R_ref
et son incertitude-type, propagée à partir des écarts-types mesurés. Il
trace aussi la courbe de transfert photonique pixel par pixel, qui donne
le gain de conversion K (DN/e-) sans aucune source calibrée.

Sans argument, il s'exécute sur des spectres simulés.
"""
import numpy as np
import matplotlib.pyplot as plt


def stats(pile):
    """Moyenne et écart-type de la moyenne (erreur standard) par pixel."""
    pile = np.asarray(pile, float)
    N = pile.shape[0]
    return pile.mean(0), pile.std(0, ddof=1), pile.std(0, ddof=1) / np.sqrt(N)


def reflectance(D, W, S, R_ref=1.0):
    """Réflectance moyenne et incertitude-type, pixel par pixel."""
    d, _, ud = stats(D)
    w, _, uw = stats(W)
    s, _, us = stats(S)
    num, den = s - d, w - d
    R = num / den * R_ref
    # dérivées partielles de R par rapport à s, w et d
    dRs = R_ref / den
    dRw = -R_ref * num / den ** 2
    dRd = R_ref * (num - den) / den ** 2
    uR = np.sqrt((dRs * us) ** 2 + (dRw * uw) ** 2 + (dRd * ud) ** 2)
    return R, uR


def ptc_pixels(D, W):
    """Gain K par ajustement de la variance temporelle sur la moyenne, tous pixels."""
    d, sd, _ = stats(D)
    w, sw, _ = stats(W)
    x, y = w - d, sw ** 2 - sd ** 2
    ok = x > 0.05 * x.max()
    K = np.sum(x[ok] * y[ok]) / np.sum(x[ok] ** 2)  # droite passant par 0
    return K, x, y


def analyse(lam, D, W, S, R_ref=1.0, trace=True):
    R, uR = reflectance(D, W, S, R_ref)
    K, x, y = ptc_pixels(D, W)
    snr = R / uR
    print(f"K = {K:.3g} DN/e-")
    print(f"SNR de R : médiane {np.median(snr):.3g}, "
          f"min {snr.min():.3g} à {lam[np.argmin(snr)]:.0f} nm")
    if trace:
        fig, axs = plt.subplots(1, 3, figsize=(12, 3.4))
        for p, nom in ((D, "obscurité"), (W, "référence"), (S, "échantillon")):
            axs[0].plot(lam, np.mean(p, 0), label=nom)
        axs[0].set(xlabel="lambda (nm)", ylabel="signal (DN)")
        axs[0].legend()
        axs[1].plot(lam, R)
        axs[1].fill_between(lam, R - 2 * uR, R + 2 * uR, alpha=0.3)
        axs[1].set(xlabel="lambda (nm)", ylabel="R (± 2 u)")
        axs[2].plot(x, y, ".", ms=2)
        xx = np.linspace(0, x.max(), 10)
        axs[2].plot(xx, K * xx, "k-", label=f"K = {K:.3g} DN/e-")
        axs[2].set(xlabel="moyenne (DN)", ylabel="variance (DN²)")
        axs[2].legend()
        fig.tight_layout()
        plt.show()
    return R, uR, K


def spectres_simules(N=16, K=0.15, sigma_r=12.0, offset=500, seed=0):
    """Spectromètre simulé : lampe halogène, capteur silicium, réflectance connue."""
    rng = np.random.default_rng(seed)
    lam = np.linspace(400, 1000, 1024)
    lampe = np.exp(-((lam - 720) / 230) ** 2)
    qe = np.clip(np.sin(np.pi * (lam - 350) / 750), 0, None)
    e_ref = 60000 * lampe * qe  # électrons par pixel pour la référence
    R_vrai = 0.2 + 0.5 / (1 + np.exp(-(lam - 650) / 25))

    def acq(e):
        el = rng.poisson(np.broadcast_to(e, (N, lam.size)))
        return np.round(K * (offset / K + el
                             + sigma_r * rng.standard_normal((N, lam.size))))

    return lam, acq(0 * e_ref), acq(e_ref), acq(e_ref * R_vrai), R_vrai


if __name__ == "__main__":
    lam, D, W, S, R_vrai = spectres_simules()
    R, uR, K = analyse(lam, D, W, S, trace=False)
    print(f"écart normalisé |R - R_vrai| / u : moyenne "
          f"{np.mean(np.abs(R - R_vrai) / uR):.2f} (attendu ≈ 0.8)")
