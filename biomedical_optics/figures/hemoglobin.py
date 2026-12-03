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
