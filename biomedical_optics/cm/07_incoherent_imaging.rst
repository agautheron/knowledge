CM7 · Incoherent imaging and diffuse optical imaging
====================================================

.. note::

   **Status: outline.** The detailed content of this session has not been
   written yet. The outline below is the plan to follow.

.. admonition:: Learning objectives
   :class: objectives

   - Describe an incoherent imaging system by its PSF and its optical transfer
     function (OTF, MTF).
   - Relate resolution, numerical aperture and wavelength.
   - Understand the principle of NIRS and diffuse optical tomography, and their
     resolution limits.

Planned outline
---------------

1. **Linear imaging systems**

   - Point spread function, convolution, shift invariance.
   - Incoherent imaging is linear in intensity.

2. **Optical transfer function**

   - OTF as Fourier transform of the intensity PSF; MTF and PTF.
   - Diffraction-limited system: Airy pattern, cut-off frequency
     :math:`2\,\text{NA}/\lambda`, Rayleigh criterion.

3. **Imaging through scattering media**

   - Loss of contrast with depth; effective PSF in turbid media.

4. **Near-infrared spectroscopy**

   - Continuous-wave fNIRS and the modified Beer-Lambert law (CM2); DPF;
     hemodynamic response.
   - Spatially resolved spectroscopy for absolute StO2.

5. **Diffuse optical tomography**

   - Forward model (diffusion), sensitivity matrix, ill-posed inverse
     problem, regularisation; resolution of the order of 5 to 10 mm.
   - Clinical applications: breast, neonatal brain, functional brain
     imaging.

Resources
---------

- arXiv:1802.07161, Fourier optics: basic concepts.
- MIT OCW 2.71, lecture on coherence.
- Wang & Wu, chapter 11 (diffuse optical tomography).
- Toast++ and Homer3 (see :doc:`../resources`).
- Tutorial :doc:`../td/td4_psf_otf_oct`.
