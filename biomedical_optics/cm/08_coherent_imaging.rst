CM8 · Coherent imaging and speckle
==================================

.. note::

   **Status: outline.** The detailed content of this session has not been
   written yet. The outline below is the plan to follow.

.. fr:: Objectifs de la séance

   - Comprendre la différence entre imagerie cohérente (linéaire en amplitude) et incohérente (linéaire en intensité).
   - Connaître les bases de l'optique de Fourier : propagation, transformée de Fourier par une lentille, fonction de transfert cohérente.
   - Expliquer l'origine du speckle et ses statistiques.
   - Comprendre le principe de l'imagerie de contraste de speckle (LSCI).

Planned outline
---------------

1. **Coherence**

   - Temporal and spatial coherence; coherence length :math:`\ell_c \approx
     \lambda^2/\Delta\lambda`.

2. **Fourier optics**

   - Angular spectrum, Fresnel and Fraunhofer propagation; the lens as a
     Fourier transformer.
   - Coherent transfer function (pupil) versus OTF (pupil autocorrelation);
     comparison of cut-off frequencies.

3. **Speckle**

   - Random phasor sum; exponential intensity statistics; contrast :math:`K
     = \sigma_I/\langle I\rangle = 1` for fully developed speckle.
   - Speckle grain size.

4. **Laser speckle contrast imaging**

   - Blurring by moving scatterers; relation between contrast, exposure time
     and decorrelation time.
   - Spatial and temporal contrast (7 × 7 pixel window); clinical
     applications (skin perfusion, neurosurgery, burns).

Resources
---------

- Zheng, Fourier Ptychographic Imaging, chapter 1.
- Voelz, Computational Fourier Optics (MATLAB).
- Clinical applications of LSCI: a review, J. Biomed. Opt. (2019),
  PMC6983474.
- BU Neurophotonics Center, LSCI page.
- Lab session :doc:`../tp/tp4_speckle_oct`.
