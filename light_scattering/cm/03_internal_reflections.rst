Lecture 3 · Internal reflections at flat interfaces of translucent layers
=========================================================================

.. admonition:: Learning objectives
   :class: objectives

   - Situate the methods of resolution of the RTE.
   - State the assumptions of the Kubelka-Munk model and of the Saunderson
     correction.
   - Explain why the internal reflectance of an interface depends on the
     angular distribution of light, hence on the scattering regime.
   - Validate a DOM implementation against Monte Carlo simulations and
     choose its hyper-parameter.

Methods of resolution of the RTE
--------------------------------

Light scattering is described by the radiative transfer equation (RTE). It
has no analytical solution in general, and several families of methods
exist:

.. list-table::
   :header-rows: 1
   :widths: 25 35 40

   * -
     - Deterministic
     - Stochastic
   * - Exact methods
     - Discrete ordinates, spherical harmonics
     - Monte Carlo
   * - Approximate methods
     - Kubelka-Munk (2 fluxes), 4 fluxes, diffusion approximation
     -

Approximate methods are fast and easy to invert (to retrieve the optical
properties from measurements), but rely on assumptions on the angular
distribution of light. This lecture shows when these assumptions fail.

Why study internal reflections?
-------------------------------

Kubelka-Munk model
~~~~~~~~~~~~~~~~~~

The **Kubelka-Munk** (KM) model describes the light in a layer of thickness
:math:`h` by two diffuse fluxes: :math:`I` going down and :math:`J` going up.
They are coupled by an absorption coefficient :math:`K` and a scattering
coefficient :math:`S`:

.. math::

   \frac{\mathrm{d}I}{\mathrm{d}z} = -(K + S)\,I + S\,J, \qquad
   -\frac{\mathrm{d}J}{\mathrm{d}z} = -(K + S)\,J + S\,I .

The model is simple and easy to use in the inverse problem. It assumes that
**all the light distributions are Lambertian**: the incident light, the
light inside the layer and the light that leaves it. It also assumes that
the layer and the surrounding media have the same refractive index (no
reflection at the interfaces).

These assumptions match the d:d measuring geometry recommended by the CIE
(International Commission on Illumination): diffuse illumination and diffuse
detection with integrating spheres. They are less valid in the common 8°:d
geometry, where the illumination is collimated.

Saunderson correction
~~~~~~~~~~~~~~~~~~~~~

Real materials (paints, plastics, papers) have a refractive index
:math:`n > 1`. Saunderson (1942) corrected the KM reflectance :math:`R` for
the reflections at the interface. With :math:`r_e` the external reflectance
for the incident light and :math:`r_i` the internal reflectance for the
diffuse light coming from inside, the measured reflectance is

.. math::

   R_m = r_e + \frac{(1 - r_e)(1 - r_i)\,R}{1 - r_i\,R} .

The light coming from inside a highly scattering medium is assumed
Lambertian, so that :math:`r_i` is the Fresnel reflectance averaged over a
Lambertian distribution:

.. math::

   r_i = 2\int_0^1 R_{21}(\mu)\,\mu\,\mathrm{d}\mu .

For :math:`n = 1.5`, :math:`r_i \approx 60\,\%`: most of the diffuse light is
trapped by **total internal reflection** beyond the critical angle
(:math:`41.8°`).

.. figure:: ../figures/ls_internal_reflections.png
   :width: 100%

   Left: Fresnel reflectance seen from inside a medium of index :math:`n`
   towards air; total internal reflection occurs beyond the critical angle.
   Right: internal reflectance of the interface for a Lambertian flux and for
   a collimated flux at normal incidence. For :math:`n = 1.5`, it goes from
   4 % to 60 %.

Case of translucent materials
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In a **translucent** layer (weakly scattering, or thin), the light reaching
the interfaces from inside is neither Lambertian nor collimated: its
angular distribution depends on the optical properties, on the depth and on
the illumination. The internal reflectances at the front (:math:`r_i`) and
back (:math:`r_i'`) interfaces then lie somewhere between two extremes, for
:math:`n = 1.5`:

- Lambertian fluxes: :math:`r_i = r_i' \approx 60\,\%` (assumption used for
  human dentin and enamel, for example);
- collimated fluxes: :math:`r_i = r_i' \approx 4\,\%`.

The question of the lecture is: **what are** :math:`r_i` **and**
:math:`r_i'` **for a given translucent layer?** Answering it requires the
angular distribution of the light at the interfaces, i.e. a solution of the
full RTE.

How to compute internal reflections?
------------------------------------

Optical parameters
~~~~~~~~~~~~~~~~~~

The layer is described by:

- the absorption coefficient :math:`\mu_a` and the scattering coefficient
  :math:`\mu_s`;
- the anisotropy factor :math:`g` of the Henyey-Greenstein phase function;
- the relative refractive index :math:`n`;
- two dimensionless quantities: the **albedo**
  :math:`\omega_0 = \mu_s/(\mu_a + \mu_s)` and the **optical thickness**
  :math:`\tau_d = (\mu_a + \mu_s)\,h`.

Geometry
~~~~~~~~

The incident light is a directional flux at normal incidence over the whole
surface. With the azimuthal symmetry, the problem is one-dimensional: all
quantities depend only on :math:`z` and :math:`\theta`. The DOM with Fresnel
boundary conditions (see :doc:`02_discrete_ordinates_diffusion`) then gives
the **angular distribution of the light at any depth**, in particular just
below each interface. The internal reflectance of an interface is the ratio
of the reflected flux to the incident flux, both seen from inside:

.. math::

   r_i = \frac{\int_0^1 R_{21}(\mu)\,I_d(0, -\mu)\,\mu\,\mathrm{d}\mu}
              {\int_0^1 I_d(0, -\mu)\,\mu\,\mathrm{d}\mu} .

For a Lambertian distribution (:math:`I_d` independent of :math:`\mu`), this
gives back the Saunderson value.

Validation of the DOM implementation
------------------------------------

A code must be validated before it is used: in practice, validating a code
takes much longer than writing it. The DOM is compared with a reference,
here **Monte Carlo** simulations (MCX, MCML), on the angular distribution of
the reflected and transmitted light. Typical validation cases are:

.. list-table::
   :header-rows: 1
   :widths: 30 15 15 10 10 10

   * - Case
     - :math:`\mu_a`
     - :math:`\mu_s`
     - :math:`g`
     - :math:`n`
     - :math:`d`
   * - Semi-infinite, isotropic
     - 0.005
     - 1
     - 0
     - 1
     - :math:`\infty`
   * - Slab, highly absorbing
     - 4
     - 1
     - 0
     - 1 / 1.5
     - 0.5
   * - Slab, highly scattering
     - 1
     - 4
     - 0
     - 1 / 1.5
     - 0.5
   * - Semi-infinite, isotropic
     - 1
     - 9
     - 0
     - 1.5
     - :math:`\infty`
   * - Slab, anisotropic
     - 1
     - 9
     - 0.8
     - 1
     - 0.2

The surrounding medium is air (:math:`\mu_a = \mu_s = 0`, :math:`n = 1`).
The coefficients are in units of an inverse length and :math:`d` in the
corresponding length. Each case tests one ingredient: absorption,
scattering, anisotropy, Fresnel boundary conditions. Results from the
literature (van de Hulst, Giovanelli) provide further references.

Hyper-parameters and their influence
------------------------------------

A **hyper-parameter** is a parameter whose value changes the accuracy of the
result without being a physical parameter. In the DOM, it is the **order**
:math:`N_n` **of the Legendre polynomial**, i.e. the number of discrete
directions.

- **Assumption**: when :math:`N_n` is large enough, the result no longer
  changes.
- **Criterion**: the relative change of the mean radiance between two
  successive orders falls below a threshold.
- **Warning**: a too large :math:`N_n` makes the matrix of the boundary
  conditions singular, so it can no longer be inverted.

The required order depends on the case:

- with index matching, :math:`N_n` depends only slightly on the anisotropy
  factor :math:`g`;
- without index matching, :math:`N_n` depends strongly on the relative index
  :math:`n`. The directions must sample the Fresnel reflectance finely, in
  particular near the critical angle where it jumps to 1.

Results
-------

The internal reflectances :math:`r_i` and :math:`r_i'` are computed as
functions of the optical thickness :math:`\tau_d` and of the anisotropy
factor :math:`g`, for a translucent medium of index :math:`n = 1.5` in air:

- for a **non-absorbing** medium (:math:`\omega_0 = 1`);
- for an **absorbing** medium (:math:`\omega_0 = 0.7`).

.. admonition:: Questions

   1. Which values do :math:`r_i` and :math:`r_i'` tend to for a very thin
      layer (:math:`\tau_d \to 0`)? For a very thick one?
   2. How does the anisotropy factor :math:`g` change the angular
      distribution of the light reaching the back interface, and therefore
      :math:`r_i'`?
   3. Why does absorption move the internal reflectances away from the
      Lambertian value?
   4. In which conditions can the Saunderson correction with
      :math:`r_i = 60\,\%` be used safely?

.. admonition:: To take away

   - Validating a code takes about ten times longer than writing it.
   - Be aware of the hyper-parameters and of the assumptions of the models.
