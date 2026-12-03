TP4 · Speckle contrast or OCT simulation (3 h)
==============================================

.. note::

   **Status: outline.** The detailed content of this session has not been
   written yet. The outline below is the plan to follow.

.. fr:: Objectifs de la séance

   - Simuler un champ de speckle et mesurer ses statistiques.
   - Calculer un contraste de speckle spatial et temporel et le relier à un écoulement.
   - Ou bien : simuler un signal d'OCT fréquentielle et mesurer la résolution axiale.

Planned outline
---------------

1. **Option A · Speckle**

   - Simulate fully developed speckle by Fourier transform of a random phase
     pupil; check exponential statistics and :math:`K = 1`.
   - Simulate moving scatterers; contrast versus exposure time; processing
     with PyLSCI.

2. **Option B · OCT**

   - Simulate the spectral interferogram of a multilayer sample; reconstruct
     the A-scan by FFT.
   - Measure the axial resolution versus source bandwidth; mirror artefact
     and dispersion.

3. **Experimental option**

   - If equipment is available: low-cost LSCI with a laser pointer and a
     webcam (Richards et al., Biomed. Opt. Express 4, 2013).

Resources
---------

- PyLSCI.
- softOCT, arXiv:2501.04522.
- CM8 :doc:`../cm/08_coherent_imaging` and CM9 :doc:`../cm/09_oct`.
