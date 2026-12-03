TP2 · Writing a Monte Carlo code (4 h)
======================================

.. note::

   **Status: outline.** The detailed content of this session has not been
   written yet. The outline below is the plan to follow.

.. fr:: Objectifs de la séance

   - Écrire soi-même un code de Monte Carlo pour le transport de photons.
   - Le valider contre la loi de Beer-Lambert et l'approximation de la diffusion.
   - L'étendre à un milieu multicouche (peau : épiderme, derme, hypoderme).

Planned outline
---------------

1. **Infinite homogeneous medium**

   - Isotropic point source; sampling step and HG angle; absorption by
     weight; fluence as a function of radius.
   - Comparison with the diffusion solution of CM4.

2. **Semi-infinite medium**

   - Collimated beam; Fresnel reflection at the surface; diffuse reflectance
     :math:`R_d` and :math:`R(\rho)`.

3. **Multilayer medium**

   - Layer crossing; three-layer skin model; depth of the absorbed energy.

4. **Analysis**

   - Statistical noise versus number of photons; computing time; comparison
     with MCML and with the same geometry simulated in MCX Cloud (TP3).

Resources
---------

- mc321.c (Jacques), tiny_mc.c (Prahl).
- MCML manual.
- CM5 :doc:`../cm/05_monte_carlo`.
