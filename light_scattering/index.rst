Light Scattering for Material Appearance
========================================

.. toctree::
   :hidden:
   :caption: Lectures

   cm/01_radiative_transfer
   cm/02_discrete_ordinates_diffusion
   cm/03_internal_reflections
   cm/04_monte_carlo

.. toctree::
   :hidden:
   :caption: Tutorial

   td/td_monte_carlo_mcx

Course taught at the Institut d'Optique Graduate School, Saint-Étienne campus,
engineering curriculum (MSc Eng level), 2023.

The main text is written in English, the language of the course; a French
version is available with the language button at the top of the page.

Overview
--------

The appearance of paints, papers, plastics, ceramics, teeth or skin is set by
the way light is **absorbed and scattered** inside the material, and by the
**reflections at its interfaces**. The course models this multiple scattering
with the **radiative transfer** formalism. Radiative transfer accounts for
absorption and for multiple, possibly anisotropic, scattering. It neglects
wave effects such as diffraction and interference.

The course covers:

1. **Radiative transfer in plane-parallel geometry**: specific intensity,
   flux, energy density, the radiative transfer equation (RTE) and the phase
   functions; first-order solution.
2. **Resolution methods**: the discrete ordinates method (DOM), which solves
   the full RTE, and the diffusion approximation, valid in highly scattering
   and weakly absorbing media.
3. **Internal reflections at flat interfaces of translucent layers**: why
   the two-flux (Kubelka-Munk) model and the Saunderson correction fail for
   translucent materials, and how the DOM computes the angular distribution
   of light and the internal reflections.
4. **Monte Carlo simulations**: main concepts, use as a reference for
   photon transport, and a practical session with the MCX software.

Learning outcomes
-----------------

At the end of the course, students should be able to:

- define the radiometric quantities of radiative transfer and derive the RTE
  by an energy balance;
- choose a phase function and relate its anisotropy factor to the scattering
  regime;
- write the RTE in plane-parallel geometry and solve it in the first-order
  approximation;
- explain the principle of the discrete ordinates method and set its
  boundary conditions, with and without index matching;
- state the assumptions of the Kubelka-Munk model and of the Saunderson
  correction, and explain why the internal reflectance depends on the angular
  distribution of light;
- set up a Monte Carlo simulation and choose its parameters (number of
  photons, simulation time, size of the domain).

Organisation
------------

.. list-table::
   :header-rows: 1
   :widths: 10 50 40

   * - #
     - Lecture
     - Associated tutorial
   * - 1
     - :doc:`cm/01_radiative_transfer`
     -
   * - 2
     - :doc:`cm/02_discrete_ordinates_diffusion`
     -
   * - 3
     - :doc:`cm/03_internal_reflections`
     -
   * - 4
     - :doc:`cm/04_monte_carlo`
     - :doc:`td/td_monte_carlo_mcx`

Prerequisites
-------------

- Radiometry: radiance, irradiance, solid angle.
- Fresnel equations at a flat interface.
- Linear ordinary differential equations, eigenvalues and eigenvectors.
- Basic programming in MATLAB (or Python) for the tutorial.

Related courses
---------------

- :doc:`../transfert_radiatif/index` (in French): full derivation of the RTE,
  diffusion approximation (dipole and Kienle methods) and DOM, with and
  without fluorescence.
- :doc:`../biomedical_optics/index`: optical properties of biological tissue
  and Monte Carlo simulation of light transport.

References
----------

- S\. Chandrasekhar, *Radiative Transfer*, Dover, 1960.
- A\. Ishimaru, *Wave Propagation and Scattering in Random Media*, Academic
  Press, 1978; reprinted by Wiley-IEEE Press, 1999.
- H\. C. van de Hulst, *Multiple Light Scattering*, Elsevier, 1980.
- P\. Kubelka and F. Munk, "Ein Beitrag zur Optik der Farbanstriche",
  *Z. Techn. Physik* 12, 593-601 (1931).
- J\. L. Saunderson, "Calculation of the color of pigmented plastics",
  *JOSA* 32(12), 727-736 (1942).
- Q\. Fang and D. A. Boas, "Monte Carlo simulation of photon migration in 3D
  turbid media accelerated by graphics processing units", *Opt. Express*
  17(22), 20178-20190 (2009).
