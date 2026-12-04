Biomedical Optics
=================

.. toctree::
   :hidden:
   :caption: Lectures (CM)

   cm/01_introduction
   cm/02_absorption
   cm/03_scattering
   cm/04_rte_diffusion
   cm/05_monte_carlo
   cm/06_optical_properties_measurement
   cm/07_imaging_speckle
   cm/08_oct_outlook

.. toctree::
   :hidden:
   :caption: Tutorials (TD)

   td/td1_beer_lambert_oximetry
   td/td2_mie_anisotropy
   td/td3_diffusion_reflectance
   td/td4_psf_otf_oct

.. toctree::
   :hidden:
   :caption: Lab sessions (TP)

   tp/tp1_monte_carlo
   tp/tp2_monte_carlo_3d

.. toctree::
   :hidden:
   :caption: Resources

   resources

Course POL2068M, Master *Ingénierie de la santé*, Université Claude Bernard
Lyon 1. Shared by three M2 tracks: *Conception et optimisation des produits de
santé*, *Medical device engineering* and *Medical imaging, signals and
systems*.

The main text is written in English, the language of the technical
documents and of the literature of the field; a French version is available
with the language button at the top of the page. The audience is mixed
(health and engineering): the physics background is recalled along the
sessions.

Overview
--------

Light is a non-ionising, inexpensive and fast probe of living tissue. It is
sensitive to the molecular composition of tissue (through absorption) and to
its microstructure (through scattering). The price to pay is that tissue
scatters light strongly, which limits the depth at which sharp images can be
formed.

This course builds the physical models needed to understand and design
optical devices for diagnosis and therapy:

1. **Optical properties of tissue**: absorption and scattering, and the
   parameters that describe them (:math:`\mu_a`, :math:`\mu_s`, :math:`g`,
   :math:`\mu_s'`).
2. **Light propagation in tissue**: radiative transfer, diffusion
   approximation, Monte Carlo simulation.
3. **Incoherent imaging**: point spread function, optical transfer function,
   diffuse optical imaging and near-infrared spectroscopy.
4. **Coherent imaging**: Fourier optics, speckle, laser speckle contrast
   imaging, optical coherence tomography.

Learning outcomes
-----------------

At the end of the course, students should be able to:

- explain the physical origin of absorption and scattering in tissue and give
  orders of magnitude of :math:`\mu_a`, :math:`\mu_s'` and :math:`g` in the
  visible and near infrared;
- use the Beer-Lambert law and its limits, and estimate blood oxygen
  saturation from measurements at two wavelengths;
- relate the size of scatterers to the anisotropy factor and to the spectral
  dependence of scattering (Rayleigh and Mie regimes);
- choose between the radiative transfer equation, the diffusion approximation
  and Monte Carlo simulation for a given geometry and regime;
- write a simple Monte Carlo photon transport code;
- describe an imaging system by its PSF and OTF, in coherent and incoherent
  illumination;
- explain the principle, resolution and limits of OCT, laser speckle contrast
  imaging and diffuse optical imaging.

Organisation
------------

.. list-table::
   :header-rows: 1
   :widths: 15 15 70

   * - Format
     - Volume
     - Content
   * - Lectures (CM)
     - 8 × 1.5 h
     - Physics of light-tissue interaction and imaging principles.
   * - Tutorials (TD)
     - 4 × 1.5 h
     - Pen-and-paper problems with realistic tissue values.
   * - Lab sessions (TP)
     - 2 × 3 h
     - Monte Carlo simulations, with your own code in Python or MATLAB, then
       in 3D with MCX Cloud.

.. list-table:: Schedule
   :header-rows: 1
   :widths: 10 45 45

   * - #
     - Lecture
     - Associated TD / TP
   * - 1
     - :doc:`cm/01_introduction`
     -
   * - 2
     - :doc:`cm/02_absorption`
     - :doc:`td/td1_beer_lambert_oximetry`
   * - 3
     - :doc:`cm/03_scattering`
     - :doc:`td/td2_mie_anisotropy`
   * - 4
     - :doc:`cm/04_rte_diffusion`
     - :doc:`td/td3_diffusion_reflectance`
   * - 5
     - :doc:`cm/05_monte_carlo`
     - :doc:`tp/tp1_monte_carlo`
   * - 6
     - :doc:`cm/06_optical_properties_measurement`
     - :doc:`tp/tp2_monte_carlo_3d`
   * - 7
     - :doc:`cm/07_imaging_speckle`
     - :doc:`td/td4_psf_otf_oct`
   * - 8
     - :doc:`cm/08_oct_outlook`
     - :doc:`td/td4_psf_otf_oct`

.. admonition:: Organisation

   Sessions last 1.5 h. The course amounts to 24 h of contact time, that is
   30 h ETD (French teaching-hour equivalent, one lecture hour counting for
   1.5 h ETD): 18 h ETD of lectures, 6 h of tutorials and 6 h of lab
   sessions. The lecture notes go further than the sessions: the parts
   marked *Going further* are not covered in class.

   **Planned assessment**: lab reports (continuous assessment) and a written
   exam on the lectures and tutorials.

Prerequisites
-------------

- Geometrical optics and the wave description of light (wavelength,
  refractive index, intensity).
- Calculus: exponentials, integrals, first-order differential equations.
- Basic Fourier analysis (for lectures 7 and 8).
- Basic programming in Python or MATLAB (for the lab sessions).

Textbooks
---------

- L. V. Wang and H.-I. Wu, *Biomedical Optics: Principles and Imaging*,
  Wiley, 2007. Main reference for this course.
- I. J. Bigio and S. Fantini, *Quantitative Biomedical Optics*, Cambridge
  University Press, 2016.
- A. J. Welch and M. J. C. van Gemert (eds.), *Optical-Thermal Response of
  Laser-Irradiated Tissue*, Springer.
- S. L. Jacques, "Optical properties of biological tissues: a review",
  *Phys. Med. Biol.* 58, R37 (2013).

The full list of resources (software, data, articles) is on the
:doc:`resources` page.
