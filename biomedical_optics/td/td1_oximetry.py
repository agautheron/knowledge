import numpy as np

# Molar extinction coefficients (cm^-1 M^-1, base 10), Prahl / OMLC
wavelengths = [750, 850]
eps_HbO2 = np.array([518.0, 1058.0])
eps_Hb = np.array([1405.24, 691.32])

# Measured absorption coefficients (cm^-1)
mu_a = np.array([0.1124, 0.1293])

# Linear system mu_a = ln(10) * E @ [HbO2, Hb]
E = np.log(10) * np.column_stack([eps_HbO2, eps_Hb])
c_HbO2, c_Hb = np.linalg.solve(E, mu_a)

HbT = c_HbO2 + c_Hb
StO2 = c_HbO2 / HbT
print(f"[HbO2] = {1e6*c_HbO2:.1f} uM, [Hb] = {1e6*c_Hb:.1f} uM")
print(f"HbT = {1e6*HbT:.1f} uM, StO2 = {100*StO2:.1f} %")
print(f"Condition number: {np.linalg.cond(E):.1f}")
