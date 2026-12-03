TP1 · Mie scattering and optical properties of a suspension (2 h)
=================================================================

.. note::

   **Status: outline.** The detailed content of this session has not been
   written yet. The outline below is the plan to follow.

.. admonition:: Learning objectives
   :class: objectives

   - Use the miepython module to compute efficiencies, anisotropy and the
     phase function.
   - Compute the optical properties of a suspension of microspheres (phantom).
   - Compare the Mie phase function with the Henyey-Greenstein one.

Planned outline
---------------

1. **Getting started**

   - Install miepython; compute :math:`Q_\text{sca}` and :math:`g` for a
     polystyrene sphere in water.

2. **Size dependence**

   - Reproduce the figure of CM3 (efficiency and anisotropy versus
     diameter); identify the Rayleigh and Mie regimes.

3. **Phase function**

   - Compute and plot the Mie phase function; fit an HG function with the
     same :math:`g` and discuss the differences (backscattering).

4. **Phantom design**

   - Compute the volume fraction of 1 µm microspheres needed to obtain
     :math:`\mu_s' = 10\ \text{cm}^{-1}` at 800 nm; spectral dependence of
     :math:`\mu_s'`.

The lab can be done in Python or in MATLAB, as you prefer. The solutions
will be provided in both languages (tabs).

Resources
---------

- miepython documentation.
- CM3 :doc:`../cm/03_scattering`; figure scripts in
  ``biomedical_optics/figures/cm03_figures.py``.
