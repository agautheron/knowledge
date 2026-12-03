TP1 · Mie scattering and optical properties of a suspension (2 h)
=================================================================

.. note::

   **Status: outline.** The detailed content of this session has not been
   written yet. The outline below is the plan to follow.

.. fr:: Objectifs de la séance

   - Utiliser le module miepython pour calculer efficacités, anisotropie et fonction de phase.
   - Calculer les propriétés optiques d'une suspension de microsphères (fantôme).
   - Comparer la fonction de phase de Mie à celle de Henyey-Greenstein.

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

.. fr::

   Le TP se fait en Python ou en MATLAB, au choix. Les corrigés seront fournis
   dans les deux langages (onglets).

Resources
---------

- miepython documentation.
- CM3 :doc:`../cm/03_scattering`; figure scripts in
  ``biomedical_optics/figures/cm03_figures.py``.
