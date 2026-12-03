CM9 · Optical coherence tomography
==================================

.. note::

   **Status: outline.** The detailed content of this session has not been
   written yet. The outline below is the plan to follow.

.. fr:: Objectifs de la séance

   - Comprendre le principe de l'interférométrie à faible cohérence.
   - Distinguer OCT temporelle (TD-OCT) et OCT fréquentielle (SD-OCT, SS-OCT).
   - Calculer les résolutions axiale et latérale et la profondeur d'imagerie.
   - Connaître les applications cliniques (ophtalmologie, dermatologie, cardiologie).

Planned outline
---------------

1. **Low-coherence interferometry**

   - Michelson interferometer with a broadband source; interference only
     within the coherence length.

2. **Time-domain OCT**

   - Scanning reference arm; A-scan, B-scan, C-scan.

3. **Fourier-domain OCT**

   - Spectral-domain (spectrometer) and swept-source OCT; depth profile by
     Fourier transform of the spectral interferogram.
   - Sensitivity advantage; mirror image and depth range.

4. **Resolution**

   - Axial: :math:`\delta z = \frac{2\ln
     2}{\pi}\frac{\lambda_0^2}{\Delta\lambda}` (Gaussian source).
   - Lateral: set by the focusing optics; trade-off with depth of field.

5. **Extensions and applications**

   - Doppler OCT, OCT angiography, polarisation-sensitive OCT.
   - Retina, coronary arteries, skin; penetration limited to 1 to 2 mm by
     scattering.

Resources
---------

- Wang & Wu, chapter 9.
- softOCT tutorial, arXiv:2501.04522.
- MIT OCW 2.717J, OCT basics.
- Tutorial :doc:`../td/td4_psf_otf_oct`, lab session
  :doc:`../tp/tp4_speckle_oct`.
