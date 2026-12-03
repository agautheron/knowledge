"""Load and plot the absorption spectra of oxy- and deoxyhemoglobin.

Needs prahl_hemoglobin.csv (molar extinction coefficients compiled by
S. Prahl, OMLC) in the current directory.
"""
import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("prahl_hemoglobin.csv", delimiter=",", skiprows=6)
wavelength = data[:, 0]                  # nm
eps_HbO2, eps_Hb = data[:, 1], data[:, 2]  # cm^-1 M^-1, decimal logarithm

# Absorption coefficient of whole blood (150 g/L of hemoglobin)
c_Hb_tot = 150 / 64500                   # mol/L
def mua_blood(S):
    return np.log(10) * c_Hb_tot * (S * eps_HbO2 + (1 - S) * eps_Hb)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
ax1.semilogy(wavelength, eps_HbO2, "r", label="HbO$_2$")
ax1.semilogy(wavelength, eps_Hb, "b", label="Hb")
ax1.set_xlabel("Wavelength (nm)")
ax1.set_ylabel("$\\varepsilon$ (cm$^{-1}$ M$^{-1}$)")
ax1.legend()
for S in (0, 0.5, 0.75, 1):
    ax2.semilogy(wavelength, mua_blood(S), label=f"S = {100*S:.0f} %")
ax2.set_xlim(600, 1000)
ax2.set_ylim(1, 50)
ax2.set_xlabel("Wavelength (nm)")
ax2.set_ylabel("$\\mu_a$ of whole blood (cm$^{-1}$)")
ax2.legend()
plt.tight_layout()
plt.show()

# Value at a given wavelength (linear interpolation)
print("eps_HbO2(660 nm) =", np.interp(660, wavelength, eps_HbO2))
print("eps_Hb(660 nm)   =", np.interp(660, wavelength, eps_Hb))
