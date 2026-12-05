"""Bruit d'une photodiode suivie d'un amplificateur transimpédance.

À partir d'un enregistrement de la tension de sortie v(t) (échantillonnée
à fs), le script calcule :

- la densité spectrale de bruit en tension (V/√Hz) par la méthode de Welch,
  puis ramenée en courant d'entrée (A/√Hz) en divisant par Rf ;
- le bruit intégré sur une bande [f1, f2] ;
- la déviation d'Allan, qui indique le temps d'intégration optimal.

Sans argument, il s'exécute sur un signal simulé (bruit blanc + 1/f +
dérive).
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch

Q = 1.602e-19
KB = 1.381e-23


def dsp(v, fs, nperseg=2 ** 14):
    """Densité spectrale unilatérale en V/√Hz (fenêtre de Hann, Welch)."""
    f, p = welch(v - v.mean(), fs=fs, nperseg=min(nperseg, len(v)),
                 window="hann", detrend="linear")
    return f[1:], np.sqrt(p[1:])


def bruit_integre(f, s, f1, f2):
    """Écart-type du bruit dans la bande [f1, f2] : racine de l'intégrale de s²."""
    m = (f >= f1) & (f <= f2)
    return np.sqrt(np.trapezoid(s[m] ** 2, f[m]))


def allan(v, fs, n_tau=40):
    """Déviation d'Allan (non recouvrante) pour des temps tau en progression géométrique."""
    N = len(v)
    m = np.unique(np.geomspace(1, N // 4, n_tau).astype(int))
    tau, sig = [], []
    for k in m:
        n = N // k
        moy = v[: n * k].reshape(n, k).mean(axis=1)
        tau.append(k / fs)
        sig.append(np.sqrt(0.5 * np.mean(np.diff(moy) ** 2)))
    return np.array(tau), np.array(sig)


def limites_theoriques(I_ph, Rf, T=295.0):
    """Densités de courant de bruit (A/√Hz) : grenaille et Johnson de Rf."""
    return np.sqrt(2 * Q * I_ph), np.sqrt(4 * KB * T / Rf)


def analyse(v, fs, Rf, I_ph=None, R=None, bande=(10.0, 1e3), trace=True):
    """R : sensibilité de la photodiode (A/W), pour la NEP (W/√Hz)."""
    f, s_v = dsp(v, fs)
    s_i = s_v / Rf
    sig_bande = bruit_integre(f, s_i, *bande)
    tau, sig_a = allan(v, fs)
    i_opt = np.argmin(sig_a)
    print(f"bruit en courant sur {bande[0]:g}-{bande[1]:g} Hz : "
          f"{sig_bande:.3g} A rms")
    print(f"plancher blanc (médiane 1-5 kHz) : "
          f"{np.median(s_i[(f > 1e3) & (f < 5e3)]):.3g} A/√Hz")
    if R is not None:
        print(f"NEP (plancher blanc) : "
              f"{np.median(s_i[(f > 1e3) & (f < 5e3)]) / R:.3g} W/√Hz")
    print(f"tau optimal : {tau[i_opt]:.3g} s, "
          f"sigma_Allan min = {sig_a[i_opt]:.3g} V")
    if I_ph is not None:
        sh, jo = limites_theoriques(I_ph, Rf)
        print(f"théorie : grenaille {sh:.3g} A/√Hz, Johnson {jo:.3g} A/√Hz")
    if trace:
        fig, axs = plt.subplots(1, 2, figsize=(10, 3.5))
        axs[0].loglog(f, s_i)
        if I_ph is not None:
            axs[0].axhline(np.hypot(sh, jo), ls="--", color="k",
                           label="grenaille + Johnson")
            axs[0].legend()
        axs[0].set(xlabel="f (Hz)", ylabel="bruit en courant (A/√Hz)")
        axs[1].loglog(tau, sig_a, "o-", ms=3)
        axs[1].set(xlabel="tau (s)", ylabel="déviation d'Allan (V)")
        fig.tight_layout()
        plt.show()
    return f, s_i, tau, sig_a


def signal_simule(fs=1e4, duree=200.0, Rf=1e6, I_ph=100e-9, seed=0):
    """Tension de sortie d'un TIA : blanc (grenaille + Johnson), 1/f et dérive."""
    rng = np.random.default_rng(seed)
    n = int(fs * duree)
    sh, jo = limites_theoriques(I_ph, Rf)
    blanc = np.hypot(sh, jo) * Rf * np.sqrt(fs / 2) * rng.standard_normal(n)
    # bruit 1/f : filtrage d'un bruit blanc dans le domaine de Fourier
    X = np.fft.rfft(rng.standard_normal(n))
    fr = np.fft.rfftfreq(n, 1 / fs)
    X[1:] /= np.sqrt(fr[1:])
    X[0] = 0
    rose = np.fft.irfft(X, n)
    rose *= 3e-6 / rose.std()
    t = np.arange(n) / fs
    return I_ph * Rf + blanc + rose + 1e-7 * t


if __name__ == "__main__":
    Rf, I_ph = 1e6, 100e-9
    v = signal_simule(Rf=Rf, I_ph=I_ph)
    analyse(v, 1e4, Rf, I_ph=I_ph, R=0.35, trace=False)
