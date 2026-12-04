CM7 · Optical imaging: PSF, OTF and speckle
===========================================

.. note::

   **Status: outline.** The detailed content of this session has not been
   written yet. The outline below is the plan to follow.

.. admonition:: Learning objectives
   :class: objectives

   - Describe an incoherent imaging system by its PSF and its optical transfer
     function (OTF, MTF).
   - Relate resolution, numerical aperture and wavelength.
   - Understand the difference between coherent imaging (linear in amplitude)
     and incoherent imaging (linear in intensity).
   - Explain the origin of speckle and the principle of laser speckle
     contrast imaging (LSCI).

Planned outline
---------------

1. **Linear imaging systems**

   - Point spread function, convolution, shift invariance.
   - Incoherent imaging is linear in intensity.

2. **Optical transfer function**

   - OTF as Fourier transform of the intensity PSF; MTF and PTF.
   - Diffraction-limited system: Airy pattern, cut-off frequency
     :math:`2\,\text{NA}/\lambda`, Rayleigh criterion.
   - Imaging through scattering media: loss of contrast with depth.

3. **Coherent imaging**

   - Temporal and spatial coherence; coherence length :math:`\ell_c \approx
     \lambda^2/\Delta\lambda`.
   - Coherent transfer function (pupil) versus OTF (pupil autocorrelation);
     comparison of cut-off frequencies.

4. **Speckle and laser speckle contrast imaging**

   - Random phasor sum; exponential intensity statistics; contrast :math:`K
     = \sigma_I/\langle I\rangle = 1` for fully developed speckle.
   - Blurring by moving scatterers; relation between contrast, exposure time
     and decorrelation time; clinical applications (skin perfusion,
     neurosurgery, burns).

Fourier optics (angular spectrum, Fresnel and Fraunhofer propagation) is
only used through its results: the lens as a Fourier transformer and the
pupil as a filter.

Resources
---------

- arXiv:1802.07161, Fourier optics: basic concepts.
- MIT OCW 2.71, lecture on coherence.
- Voelz, Computational Fourier Optics (MATLAB).
- Clinical applications of LSCI: a review, J. Biomed. Opt. (2019),
  PMC6983474.
- Tutorial :doc:`../td/td4_psf_otf_oct`.
