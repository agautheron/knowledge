"""Coefficients d'extinction molaire de l'hémoglobine (proche infrarouge).

Valeurs ponctuelles de la compilation de S. Prahl (OMLC,
https://omlc.org/spectra/hemoglobin/), en cm^-1/M (base 10).
Pour une courbe complète, télécharger la table OMLC.
"""
import numpy as np

# longueur d'onde (nm) : (epsilon HbO2, epsilon Hb)
EPSILON = {
    660: (319.6, 3226.56),
    750: (518.0, 1405.24),
    800: (816.0, 761.72),
    850: (1058.0, 691.32),
    940: (1214.0, 693.04),
}

HB_MOLAR_MASS = 64500.0        # g/mol
HB_BLOOD = 150.0               # g/L dans le sang total


def mua_blood(wavelength, saturation):
    """Coefficient d'absorption du sang total (cm^-1)."""
    eps_o, eps_d = EPSILON[wavelength]
    c = HB_BLOOD / HB_MOLAR_MASS
    return np.log(10) * (saturation * eps_o + (1 - saturation) * eps_d) * c


# Spectres complets ---------------------------------------------------------
import os as _os
_DATA = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "data")


def load_hemoglobin():
    """Spectres complets 250-1000 nm (Prahl) : lambda (nm), eps HbO2, eps Hb.

    Coefficients d'extinction molaire en cm^-1/M, logarithme décimal.
    """
    d = np.loadtxt(_os.path.join(_DATA, "prahl_hemoglobin.csv"),
                   delimiter=",", skiprows=6)
    return d[:, 0], d[:, 1], d[:, 2]


def load_water():
    """Absorption de l'eau pure 200-1000 nm (Hale et Querry) : lambda, mu_a (cm^-1)."""
    d = np.loadtxt(_os.path.join(_DATA, "hale_querry_water.csv"),
                   delimiter=",", skiprows=6)
    return d[:, 0], d[:, 1]


def mua_blood_spectrum(saturation, wavelength=None):
    """mu_a du sang total (cm^-1) sur le spectre de Prahl, ou interpolé."""
    lam, eps_o, eps_d = load_hemoglobin()
    c = HB_BLOOD / HB_MOLAR_MASS
    mua = np.log(10) * (saturation * eps_o + (1 - saturation) * eps_d) * c
    if wavelength is None:
        return lam, mua
    return np.interp(wavelength, lam, mua)


def mua_melanosome(wavelength):
    """mu_a de l'intérieur d'un mélanosome (cm^-1), loi de puissance de
    Jacques (Phys. Med. Biol. 58, R37, 2013)."""
    return 519.0 * (np.asarray(wavelength) / 500.0) ** -3.5
