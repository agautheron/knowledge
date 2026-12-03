"""Figures du CM1 : atténuation balistique et diffuse."""
import os
import numpy as np
import matplotlib.pyplot as plt
import style  # noqa: F401  (style commun du dépôt)

here = os.path.dirname(os.path.abspath(__file__))

mu_a, mu_s, g = 0.1, 100.0, 0.9          # cm^-1, tissu mou typique en NIR
mu_s_p = mu_s * (1 - g)
mu_eff = np.sqrt(3 * mu_a * (mu_a + mu_s_p))

z = np.linspace(0, 3, 500)               # cm
fig, ax = plt.subplots(figsize=(3.6, 2.4), layout="constrained")
ax.semilogy(10 * z, np.exp(-(mu_a + mu_s) * z), label="ballistic, $e^{-\\mu_t z}$")
ax.semilogy(10 * z, np.exp(-mu_eff * z), label="diffuse, $e^{-\\mu_{eff} z}$")
ax.semilogy(10 * z, np.exp(-mu_a * z), "--", label="absorption only, $e^{-\\mu_a z}$")
ax.set_ylim(1e-12, 2)
ax.set_xlabel("Depth $z$ (mm)")
ax.set_ylabel("Relative intensity")
ax.set_title(f"$\\mu_a$={mu_a} cm$^{{-1}}$, $\\mu_s$={mu_s:g} cm$^{{-1}}$, g={g}")
ax.legend()
fig.savefig(os.path.join(here, "cm01_attenuation.png"))
