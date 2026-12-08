CM4 · Radiative transfer equation and diffusion approximation
=============================================================

.. admonition:: Learning objectives
   :class: objectives

   - Derive the radiative transfer equation (RTE) from a photon balance.
   - Derive the diffusion approximation and know its conditions of validity.
   - Use the solutions in infinite and semi-infinite media (image sources,
     spatially resolved reflectance).
   - Define :math:`\mu_\text{eff}` and the penetration depth.

Slides of this lecture: `CM4 slides <../slides/cm04/index.html>`__.

CM2 and CM3 described a single interaction: one absorption, one scattering
event. In tissue, a photon is scattered hundreds of times before it is
absorbed or leaves the tissue. This session builds the equation that
describes this multiple scattering, the **radiative transfer equation**
(RTE), and its simplest useful approximation, the **diffusion equation**,
which gives analytical formulas for the light distribution and for the
signals measured at the surface.

Radiometric quantities
----------------------

Light is described by its **radiance** :math:`L(\mathbf{r}, \hat{\mathbf{s}},
t)`: the power flowing at point :math:`\mathbf{r}` in the direction
:math:`\hat{\mathbf{s}}`, per unit area perpendicular to
:math:`\hat{\mathbf{s}}` and per unit solid angle
(:math:`\text{W}\,\text{m}^{-2}\,\text{sr}^{-1}`). It is the quantity that
the RTE describes. Two angular integrals of the radiance are used
constantly:

.. math::

   \Phi(\mathbf{r}, t) = \int_{4\pi} L(\mathbf{r}, \hat{\mathbf{s}}, t)\,
   \mathrm{d}\Omega
   \qquad
   \mathbf{J}(\mathbf{r}, t) = \int_{4\pi} L(\mathbf{r}, \hat{\mathbf{s}}, t)\,
   \hat{\mathbf{s}}\, \mathrm{d}\Omega.

- The **fluence rate** :math:`\Phi` (:math:`\text{W}\,\text{m}^{-2}`)
  counts the light arriving from all directions. The power absorbed per unit
  volume is :math:`\mu_a \Phi`: this is the quantity that matters for
  photodynamic therapy or for heating.
- The **flux vector** :math:`\mathbf{J}` (:math:`\text{W}\,\text{m}^{-2}`)
  is the net power flow. Its component normal to the surface is the
  **diffuse reflectance** measured by a detector placed on the skin.

.. note::

   The course :doc:`../../transfert_radiatif/index` writes the
   radiance :math:`I` and normalises the phase function to
   :math:`\int p\,\mathrm{d}\Omega = 4\pi`. Here, as in Wang & Wu and in
   CM3, the radiance is :math:`L` and :math:`\int_{4\pi} p\,\mathrm{d}\Omega
   = 1`. The physics is the same.

The radiative transfer equation
-------------------------------

Photon balance
~~~~~~~~~~~~~~

Consider a small cylinder of cross-section :math:`\mathrm{d}A` and length
:math:`\mathrm{d}s` along the direction :math:`\hat{\mathbf{s}}`, and count
the photons travelling in this direction (within :math:`\mathrm{d}\Omega`).
Five terms change their number:

.. figure:: ../figures/cm04_rte_balance.png
   :width: 85%

   Balance of the radiance in a small cylinder along the direction
   :math:`\hat{\mathbf{s}}`. Absorption and scattering out of
   :math:`\hat{\mathbf{s}}` remove photons; scattering from all other
   directions into :math:`\hat{\mathbf{s}}`, and sources, add photons.

1. **Transport**: the difference between the photons leaving and entering
   the cylinder, :math:`\hat{\mathbf{s}}\cdot\nabla L`.
2. **Absorption**: loss :math:`\mu_a L`.
3. **Out-scattering**: photons scattered into another direction, loss
   :math:`\mu_s L`.
4. **In-scattering**: photons coming from any direction
   :math:`\hat{\mathbf{s}}'` and scattered into :math:`\hat{\mathbf{s}}`,
   gain :math:`\mu_s \int p(\hat{\mathbf{s}}'\cdot\hat{\mathbf{s}})\,
   L(\hat{\mathbf{s}}')\,\mathrm{d}\Omega'`, weighted by the phase function
   of CM3.
5. **Sources**: :math:`S(\mathbf{r}, \hat{\mathbf{s}}, t)`, power emitted
   per unit volume and solid angle.

The equation
~~~~~~~~~~~~

The change in time of the photon density, :math:`(1/c)\,\partial L/\partial
t`, is the sum of these terms:

.. math::
   :label: rte

   \frac{1}{c}\frac{\partial L}{\partial t}
   = -\hat{\mathbf{s}}\cdot\nabla L
     - \mu_t L
     + \mu_s \int_{4\pi} p(\hat{\mathbf{s}}'\cdot\hat{\mathbf{s}})\,
       L(\mathbf{r}, \hat{\mathbf{s}}', t)\,\mathrm{d}\Omega'
     + S(\mathbf{r}, \hat{\mathbf{s}}, t),

with :math:`\mu_t = \mu_a + \mu_s` and :math:`c` the speed of light in the
tissue (:math:`c = c_0/n \approx 0.21\ \text{mm/ps}` for :math:`n = 1.4`).
This is the **radiative transfer equation**, also called the Boltzmann
transport equation. It neglects wave effects (interference, polarisation),
which is justified for the incoherent, multiply scattered light of
interest here. Coherent effects come back in CM7 and CM8.

Three forms are used, depending on the source:

- **steady state** (continuous source): :math:`\partial L/\partial t = 0`;
- **time domain** (picosecond pulse): the full equation;
- **frequency domain** (source modulated at angular frequency
  :math:`\omega`): for a modulated part :math:`\tilde L\, e^{j\omega t}`, the
  time derivative becomes a complex absorption, :math:`\mu_a \to \mu_a +
  j\omega/c`.

The RTE has six variables (three for position, two for direction, one for
time) and an integral term: analytical solutions exist only for very simple
geometries. Two strategies are used in practice: **approximate** it
(diffusion approximation, this session) or **solve it statistically** with
the Monte Carlo method (:doc:`05_monte_carlo`).

The diffusion approximation
---------------------------

Nearly isotropic radiance
~~~~~~~~~~~~~~~~~~~~~~~~~

Far from the sources, after many scattering events, light has lost the
memory of its initial direction (CM3): the radiance is **almost isotropic**.
The diffusion approximation keeps only the first two terms of its
expansion in spherical harmonics (the :math:`P_1` approximation):

.. math::
   :label: p1

   L(\mathbf{r}, \hat{\mathbf{s}}, t) \approx
   \frac{1}{4\pi}\,\Phi(\mathbf{r}, t)
   + \frac{3}{4\pi}\,\mathbf{J}(\mathbf{r}, t)\cdot\hat{\mathbf{s}}.

The first term is isotropic; the second is a small anisotropy along the
flux. One checks that the angular integrals of :eq:`p1` give back
:math:`\Phi` and :math:`\mathbf{J}`.

Fick's law and the diffusion equation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Integrating the RTE :eq:`rte` over all directions gives the **energy
balance** (the scattering terms cancel, since scattering does not destroy
photons):

.. math::
   :label: continuity

   \frac{1}{c}\frac{\partial \Phi}{\partial t} + \nabla\cdot\mathbf{J}
   = -\mu_a \Phi + S_0,

where :math:`S_0` is the isotropic part of the source. Multiplying the RTE
by :math:`\hat{\mathbf{s}}` before integrating, inserting :eq:`p1`, and
assuming that the flux varies slowly in time
(:math:`\lvert\partial\mathbf{J}/\partial t\rvert \ll c\,\mu_t'\lvert\mathbf{J}\rvert`)
and that the source is isotropic gives **Fick's law**:

.. math::
   :label: fick

   \mathbf{J} = -D\,\nabla\Phi,
   \qquad
   D = \frac{1}{3(\mu_a + \mu_s')} = \frac{1}{3\mu_t'}.

Light flows from high to low fluence, like heat or a diffusing chemical.
The **diffusion coefficient** :math:`D` has the dimension of a length
(:math:`D \approx 0.33` mm for :math:`\mu_s' = 1\ \text{mm}^{-1}`). Only
:math:`\mu_s' = \mu_s(1-g)` appears: this is the similarity relation of
CM3. Inserting :eq:`fick` into :eq:`continuity` gives the **diffusion
equation**:

.. math::
   :label: diffusion

   \frac{1}{c}\frac{\partial \Phi}{\partial t}
   - \nabla\cdot\left(D\,\nabla\Phi\right) + \mu_a \Phi
   = S_0(\mathbf{r}, t).

The unknown is now a scalar, :math:`\Phi(\mathbf{r}, t)`, instead of the
radiance: the direction variables have disappeared.

Validity
~~~~~~~~

The approximation requires an almost isotropic radiance, hence:

- **scattering dominates absorption**: :math:`\mu_s' \gg \mu_a` (in
  practice :math:`\mu_s'/\mu_a > 10`). This holds in the therapeutic window,
  not in the blue-green, where blood absorbs strongly;
- **distances larger than a few transport mean free paths**
  :math:`\ell^* = 1/\mu_t'` from the sources and boundaries;
- **no non-scattering regions** (cerebrospinal fluid, cysts, the vitreous
  humour), where light propagates in straight lines.

These limits are quantified below by comparison with Monte Carlo
simulations.

Solutions
---------

Infinite medium
~~~~~~~~~~~~~~~

For an isotropic point source of power :math:`P` in an infinite medium, in
steady state, the diffusion equation has the solution

.. math::
   :label: infinite

   \Phi(r) = \frac{P}{4\pi D\, r}\, e^{-\mu_\text{eff}\, r},
   \qquad
   \mu_\text{eff} = \sqrt{\frac{\mu_a}{D}} = \sqrt{3\mu_a(\mu_a + \mu_s')}.

The **effective attenuation coefficient** :math:`\mu_\text{eff}` sets the
decay of diffuse light, and its inverse :math:`\delta = 1/\mu_\text{eff}` is
the **penetration depth** used in CM1 and in TD1. It depends on both
:math:`\mu_a` and :math:`\mu_s'`: scattering lengthens the photon paths and
therefore increases the chance of absorption. For :math:`\mu_a = 0.01\
\text{mm}^{-1}` and :math:`\mu_s' = 1\ \text{mm}^{-1}`, :math:`\delta
\approx 5.7` mm, much shorter than the absorption length
:math:`1/\mu_a = 100` mm.

.. figure:: ../figures/cm04_fluence_infinite.png
   :width: 100%

   Fluence rate around a point source in an infinite medium (left). The
   product :math:`r\,\Phi(r)` decreases exponentially with a slope
   :math:`-\mu_\text{eff}` (right): measuring this slope gives
   :math:`\mu_\text{eff}`.

Boundary conditions
~~~~~~~~~~~~~~~~~~~

Tissue has a surface. At the surface, no diffuse light comes from outside:
the inward part of the radiance is zero, apart from the light reflected
back inside by the index mismatch (Fresnel reflection, CM1). Within the
diffusion approximation, this condition is replaced by a simpler one: the
fluence vanishes on an **extrapolated boundary**, at a distance

.. math::
   :label: zb

   z_b = 2AD, \qquad A = \frac{1 + R_\text{eff}}{1 - R_\text{eff}}

outside the tissue, where :math:`R_\text{eff}` is the fraction of diffuse
light reflected back at the surface. :math:`A = 1` without index mismatch;
:math:`A \approx 3.2` for :math:`n = 1.4` (empirical fit of Groenhuis et
al., 1983). The extrapolated boundary is thus a few millimetres outside the
skin.

Semi-infinite medium: the dipole model
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A narrow collimated beam (**pencil beam**) enters the tissue at the origin.
The collimated photons are scattered for the first time at a depth of the
order of :math:`1/\mu_t'`. Farrell, Patterson and Wilson (1992) replace the
beam by an **isotropic point source** at depth :math:`z_0 = 1/\mu_t'`, of
strength :math:`a' = \mu_s'/\mu_t'`. To make the fluence vanish on the
extrapolated boundary, they add a **negative image source**, symmetric with
respect to that boundary, at :math:`z = -(z_0 + 2z_b)`:

.. figure:: ../figures/cm04_dipole.png
   :width: 70%

   Dipole model for a pencil beam on a semi-infinite tissue. The beam is
   replaced by an isotropic source at :math:`z_0 = 1/\mu_t'`, and the
   boundary condition by a negative image source symmetric with respect to
   the extrapolated boundary.

The fluence is the sum of the two infinite-medium solutions
:eq:`infinite`. The diffuse reflectance at distance :math:`\rho` from the
beam is the flux leaving through the surface, :math:`R(\rho) = -J_z =
D\,\partial\Phi/\partial z|_{z=0}` (with :math:`z` pointing into the
tissue):

.. math::
   :label: farrell

   R(\rho) = \frac{a'}{4\pi}\left[
     z_0\left(\mu_\text{eff} + \frac{1}{r_1}\right)\frac{e^{-\mu_\text{eff} r_1}}{r_1^2}
     + (z_0 + 2z_b)\left(\mu_\text{eff} + \frac{1}{r_2}\right)
       \frac{e^{-\mu_\text{eff} r_2}}{r_2^2}
   \right],

with :math:`r_1 = \sqrt{z_0^2 + \rho^2}` and :math:`r_2 =
\sqrt{(z_0 + 2z_b)^2 + \rho^2}`, the distances from the detector to the two
sources. :math:`R(\rho)` is a power per unit area for a unit incident power
(:math:`\text{mm}^{-2}`).

Spatially resolved reflectance
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Formula :eq:`farrell` is the basis of **spatially resolved spectroscopy**:
several detectors at different distances :math:`\rho` measure
:math:`R(\rho)`, and fitting :eq:`farrell` gives :math:`\mu_a` and
:math:`\mu_s'`.

.. figure:: ../figures/cm04_reflectance.png
   :width: 100%

   Spatially resolved reflectance (Farrell model, :math:`n = 1.4`). Left:
   effect of absorption, which mostly changes the slope at large distances.
   Right: effect of scattering, which changes both the level close to the
   source and the slope.

At large distances (:math:`\rho \gg z_0, z_b`), :eq:`farrell` simplifies
to :math:`R(\rho) \propto e^{-\mu_\text{eff}\rho}/\rho^2`: the slope of
:math:`\ln[\rho^2 R(\rho)]` gives :math:`\mu_\text{eff}`. A single slope
cannot separate :math:`\mu_a` and :math:`\mu_s'`, which both enter
:math:`\mu_\text{eff}`. The absolute level of :math:`R(\rho)`, or a
time-resolved measurement, is also needed. This inverse problem is studied
in :doc:`../td/td3_diffusion_reflectance` and in CM6.

Time-resolved reflectance
~~~~~~~~~~~~~~~~~~~~~~~~~

*Going further: this section is not covered in class.*

For a short pulse, the same dipole model applied to the time-dependent
equation :eq:`diffusion` gives the **temporal point spread function**
(TPSF) measured at distance :math:`\rho` (Patterson, Chance and Wilson,
1989; Kienle and Patterson, 1997):

.. math::
   :label: tpsf

   R(\rho, t) = \frac{1}{2}\,(4\pi D c)^{-3/2}\, t^{-5/2}\,
   e^{-\mu_a c t}
   \left[ z_0\, e^{-r_1^2/(4Dct)} + (z_0 + 2z_b)\, e^{-r_2^2/(4Dct)} \right].

.. figure:: ../figures/cm04_tpsf.png
   :width: 60%

   Time-resolved reflectance at 20 mm from a picosecond pulse. The photons
   arrive over a few nanoseconds. The rise depends mostly on scattering; at
   long times, the decay slope is :math:`-\mu_a c`.

The rising edge depends mostly on :math:`\mu_s'` (through :math:`D`), and
at long times :math:`\ln R` decreases linearly with slope :math:`-\mu_a c`:
a time-resolved measurement separates absorption and scattering. In the
frequency domain, the same information appears as the attenuation and the
phase shift of a modulated signal.

Comparison with Monte Carlo
---------------------------

*Going further: this section is not covered in class.*

The diffusion approximation fails where the radiance is not isotropic. The
figure compares :eq:`farrell` with a Monte Carlo simulation of the full RTE
(:doc:`05_monte_carlo`) for a tissue with :math:`g = 0.9`.

.. figure:: ../figures/cm04_da_vs_mc.png
   :width: 70%

   Spatially resolved reflectance computed with the diffusion approximation
   (Farrell model) and with a Monte Carlo simulation of :math:`10^5` photon
   packets, for an index-matched semi-infinite medium. Bottom: ratio of the
   two. Below about one transport mean free path :math:`\ell^*` (grey band),
   the diffusion model fails.

Close to the source (:math:`\rho < \ell^*`), the detected photons have been
scattered only a few times and many leave the tissue in the first
millimetre: the diffusion model underestimates the reflectance there, by a
factor of two or more. Between one and two :math:`\ell^*`, it is still off
by 10 to 15 %; beyond about three :math:`\ell^*`, the two agree within the
Monte Carlo noise. The diffusion approximation is therefore the standard
model for diffuse optical spectroscopy and tomography with source-detector
distances of 1 to 4 cm, but not for short-distance probes (a few hundred
micrometres, used in endoscopy), nor for strongly absorbing wavelengths.
There, Monte Carlo is needed.

Summary
-------

- The RTE :eq:`rte` is a balance of photons: transport, absorption,
  scattering out of and into each direction, sources.
- When scattering dominates and far from sources and boundaries, the
  radiance is almost isotropic. The fluence obeys the diffusion equation
  :eq:`diffusion`, with :math:`D = 1/(3\mu_t')`.
- Diffuse light decays as :math:`e^{-\mu_\text{eff} r}`, with
  :math:`\mu_\text{eff} = \sqrt{3\mu_a(\mu_a + \mu_s')}`; the penetration
  depth is :math:`\delta = 1/\mu_\text{eff}`.
- For a semi-infinite tissue, the dipole model (Farrell 1992) gives the
  spatially resolved reflectance :eq:`farrell` and the time-resolved
  reflectance :eq:`tpsf`.
- The diffusion approximation fails below about one :math:`\ell^*` from the
  source, at high absorption, and in non-scattering regions.

Self-assessment questions
-------------------------

1. Which terms of the RTE disappear when it is integrated over all
   directions? Why?
2. Compute :math:`D`, :math:`\mu_\text{eff}` and :math:`\delta` for
   :math:`\mu_a = 0.02\ \text{mm}^{-1}` and :math:`\mu_s' = 1.5\
   \text{mm}^{-1}`.
3. Two tissues have the same :math:`\mu_\text{eff}`. Can spatially
   resolved reflectance at large distances distinguish them? What other
   measurement can?
4. A probe has a source-detector distance of 300 µm, in a tissue with
   :math:`\mu_s' = 1.5\ \text{mm}^{-1}`. Can you use the diffusion
   approximation?

.. solution::

   1. The in-scattering and out-scattering terms cancel: integrated over
      all directions, the light scattered out of every direction is
      exactly the light scattered into the other directions (the phase
      function is normalised). Scattering redistributes photons without
      destroying them; only absorption remains.
   2. :math:`D = 1/[3(0.02 + 1.5)] = 0.219` mm;
      :math:`\mu_\text{eff} = \sqrt{0.02/0.219} = 0.302\ \text{mm}^{-1}`;
      :math:`\delta = 3.3` mm.
   3. No: at large distances, :math:`R(\rho) \propto
      e^{-\mu_\text{eff}\rho}/\rho^2` depends only on
      :math:`\mu_\text{eff}`. The absolute value of :math:`R(\rho)` (which
      requires a calibration), measurements close to the source, or a
      time-resolved (or frequency-domain) measurement, where the late decay
      gives :math:`\mu_a` alone, can separate them.
   4. No: :math:`\ell^* = 1/\mu_t' \approx 0.66` mm, larger than the
      source-detector distance. The detected photons have been scattered
      only a few times. A Monte Carlo model, or a model that accounts for
      the phase function, is needed.

Further reading
---------------

- Wang & Wu, chapters 4 (RTE) and 5 (diffusion theory).
- T. J. Farrell, M. S. Patterson, B. Wilson, "A diffusion theory model of
  spatially resolved, steady-state diffuse reflectance for the noninvasive
  determination of tissue optical properties in vivo", *Med. Phys.* 19, 879
  (1992).
- M. S. Patterson, B. Chance, B. C. Wilson, "Time resolved reflectance and
  transmittance for the noninvasive measurement of tissue optical
  properties", *Appl. Opt.* 28, 2331 (1989).
- A. Kienle, M. S. Patterson, "Improved solutions of the steady-state and
  the time-resolved diffusion equations for reflectance from a
  semi-infinite turbid medium", *J. Opt. Soc. Am. A* 14, 246 (1997).
- Detailed derivations in the course
  :doc:`../../transfert_radiatif/index`:
  :doc:`../../transfert_radiatif/base/01_etablissement_etr`,
  :doc:`../../transfert_radiatif/da/03_approximation_diffusion`,
  :doc:`../../transfert_radiatif/da/06_da_2d_dipoles_sans_fluo`.
