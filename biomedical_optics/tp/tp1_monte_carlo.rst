TP1 · Writing a Monte Carlo code (3 h)
======================================

.. note::

   **Status: outline.** The detailed content of this session has not been
   written yet. The outline below is the plan to follow.

.. admonition:: Learning objectives
   :class: objectives

   - Write your own Monte Carlo code for photon transport.
   - Validate it against the Beer-Lambert law and the diffusion approximation.
   - If time allows, extend it to a multilayer medium (skin: epidermis,
     dermis, hypodermis).

Planned outline
---------------

1. **Infinite homogeneous medium**

   - Isotropic point source; sampling step and HG angle; absorption by
     weight; fluence as a function of radius.
   - Comparison with the diffusion solution of CM4.

2. **Semi-infinite medium**

   - Collimated beam; Fresnel reflection at the surface; diffuse reflectance
     :math:`R_d` and :math:`R(\rho)`.

3. **Multilayer medium** (optional)

   - Layer crossing; three-layer skin model; depth of the absorbed energy.

4. **Analysis**

   - Statistical noise versus number of photons; computing time; comparison
     with MCML and with the same geometry simulated in MCX Cloud (TP2).

Resources
---------

- mc321.c (Jacques), tiny_mc.c (Prahl).
- MCML manual.
- CM5 :doc:`../cm/05_monte_carlo`.
