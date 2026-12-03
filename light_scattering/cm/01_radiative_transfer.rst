Lecture 1 · Radiative transfer in plane-parallel geometry
=========================================================

.. admonition:: Learning objectives
   :class: objectives

   - Define the specific intensity, the flux and the energy density.
   - Derive the radiative transfer equation (RTE) by an energy balance.
   - Know the usual phase functions and their normalisation.
   - Split the intensity into reduced and diffuse parts and solve the RTE in
     the first-order approximation.

Introduction
------------

The transport theory of light (or **radiative transfer** formalism) models
light propagation in a medium containing particles. It accounts for
absorption and multiple scattering, possibly anisotropic, but neglects wave
effects (diffraction, interference). It gives the **specific intensity**, so
detailed angular effects can be studied.

The formalism has been developed since the 1950s after the pioneering work
of S. Chandrasekhar, Nobel Prize in physics in 1983 for his theoretical
studies of stellar structure and evolution. Its applications include skin
optics, marine optics, paper and paint optics, computer graphics (BRDF
modelling) and the propagation of radiant energy in planetary and stellar
atmospheres.

Plane-parallel geometry
-----------------------

Only the **plane-parallel** (or *slab*) geometry is considered: a layer of
thickness :math:`d` between the planes :math:`z = 0` and :math:`z = d`. The
semi-infinite medium is the limit :math:`d \to \infty`.

The incident flux is collimated, at normal incidence and uniform over the
illuminated surface. The problem is then invariant by translation along
:math:`x` and :math:`y` and has an **azimuthal symmetry**: all quantities
depend only on the depth :math:`z` and on the polar angle :math:`\theta`
measured from the :math:`+z` axis. This is no longer true at oblique
incidence.

Specific intensity, flux and energy density
-------------------------------------------

The quantities of radiative transfer are those of radiometry. The **specific
intensity** :math:`I` (also called radiance, *luminance* in French) is defined
by the power flowing through a surface :math:`\mathrm{d}S` around
:math:`\mathbf{r}`, within a solid angle :math:`\mathrm{d}\Omega` around the
direction :math:`\hat{\boldsymbol{\Omega}}` and in a frequency interval
:math:`\mathrm{d}\nu`:

.. math::

   \mathrm{d}\Phi = I(\mathbf{r}, \hat{\boldsymbol{\Omega}}, \nu)\,
   \cos\alpha \,\mathrm{d}S\,\mathrm{d}\Omega\,\mathrm{d}\nu,
   \qquad \cos\alpha = \hat{\mathbf{n}} \cdot \hat{\boldsymbol{\Omega}}.

Its unit is W·m⁻²·sr⁻¹·Hz⁻¹. In most problems no energy is exchanged between
frequencies, so the RTE is solved independently for each wavelength and the
frequency is omitted.

The **flux** vector (W·m⁻²) is

.. math::

   \mathbf{F}(\mathbf{r}) = \int_{4\pi} I(\mathbf{r}, \hat{\boldsymbol{\Omega}})
   \,\hat{\boldsymbol{\Omega}}\,\mathrm{d}\Omega .

In plane-parallel geometry, with :math:`\mu = \cos\theta`, the fluxes
flowing towards positive and negative :math:`z` are

.. math::

   F^+(z) = 2\pi \int_0^1 I(z, \mu)\,\mu\,\mathrm{d}\mu, \qquad
   F^-(z) = -2\pi \int_{-1}^0 I(z, \mu)\,\mu\,\mathrm{d}\mu,

and the net flux is :math:`F = F^+ - F^- = 2\pi\int_{-1}^1 I\,\mu\,
\mathrm{d}\mu`. In radiometric terms, :math:`F^\pm` is an irradiance for a
flux arriving on a surface and an exitance for a flux leaving it.

The **energy density** (J·m⁻³) is

.. math::

   u(z) = \frac{1}{c}\int_{4\pi} I\,\mathrm{d}\Omega
        = \frac{2\pi}{c}\int_{-1}^{1} I(z, \mu)\,\mathrm{d}\mu .

It follows from the energy :math:`I\,\mathrm{d}S\,\mathrm{d}\Omega\,
\mathrm{d}t` that crosses :math:`\mathrm{d}S` during :math:`\mathrm{d}t` and
fills the volume :math:`\mathrm{d}S\,c\,\mathrm{d}t`.

The radiative transfer equation
-------------------------------

Energy balance
~~~~~~~~~~~~~~

Consider a small cylinder of cross-section :math:`\mathrm{d}S` and length
:math:`\mathrm{d}s` built around a direction :math:`\hat{\boldsymbol{\Omega}}`.
The power in the solid angle :math:`\mathrm{d}\Omega` changes along the
cylinder by :math:`(\mathrm{d}I/\mathrm{d}s)\,\mathrm{d}S\,\mathrm{d}\Omega\,
\mathrm{d}s`. The change has three origins (emission is not considered):

1. **absorption**;
2. light **scattered out** of :math:`\mathrm{d}\Omega`;
3. light **scattered into** :math:`\mathrm{d}\Omega` from all the other
   directions :math:`\mathrm{d}\Omega'`.

Losses 1 and 2 are written with the absorption and scattering coefficients
:math:`\mu_a` and :math:`\mu_s` (m⁻¹):
:math:`-(\mu_a + \mu_s)\,I\,\mathrm{d}S\,\mathrm{d}\Omega\,\mathrm{d}s`.
For identical particles scattering independently,
:math:`\mu_a = \rho\,\sigma_a` and :math:`\mu_s = \rho\,\sigma_s`, with
:math:`\rho` the particle concentration and :math:`\sigma_{a,s}` the
absorption and scattering cross-sections. These can be computed with
electromagnetic theory (Mie theory for spheres), but are most often measured.

Phase function
~~~~~~~~~~~~~~

The gain 3 needs the **phase function**
:math:`p(\hat{\boldsymbol{\Omega}}, \hat{\boldsymbol{\Omega}}')`: the
fraction of the flux arriving from :math:`\hat{\boldsymbol{\Omega}}'` that is
scattered towards :math:`\hat{\boldsymbol{\Omega}}`. In this course it is
normalised to the **albedo** :math:`\omega_0`:

.. math::

   \frac{1}{4\pi}\int_{4\pi} p(\hat{\boldsymbol{\Omega}},
   \hat{\boldsymbol{\Omega}}')\,\mathrm{d}\Omega' = \omega_0
   = \frac{\mu_s}{\mu_a + \mu_s}.

:math:`\omega_0 = 1` means no absorption (conservative transport). In a
homogeneous medium the phase function depends only on the scattering angle
:math:`\Theta`, with

.. math::

   \cos\Theta = \hat{\boldsymbol{\Omega}} \cdot \hat{\boldsymbol{\Omega}}'
   = \mu\mu' + \sqrt{1-\mu^2}\sqrt{1-\mu'^2}\,\cos(\varphi - \varphi').

The most used phase functions are:

- the **uniform** phase function (isotropic scattering);
- the **Rayleigh** phase function, for particles much smaller than the
  wavelength: :math:`p(\cos\Theta) \propto 1 + \cos^2\Theta`;
- the **Mie** phase function, exact solution of Maxwell's equations for a
  spherical particle of any size;
- the **Henyey-Greenstein** (HG) phase function, empirical, whose parameter
  :math:`g` (the mean cosine of the scattering angle, or anisotropy factor)
  tunes the anisotropy:

  .. math::

     p(\cos\Theta) \propto \frac{1-g^2}{(1+g^2-2g\cos\Theta)^{3/2}} .

.. figure:: ../figures/ls_phase_functions.png
   :width: 75%

   Henyey-Greenstein phase functions for several values of :math:`g`, and
   Rayleigh phase function, normalised to :math:`\omega_0 = 1` (radial log
   scale). :math:`g > 0`: forward scattering; :math:`g < 0`: backward
   scattering; :math:`g = 0`: isotropic.

Equation of transfer
~~~~~~~~~~~~~~~~~~~~

The energy balance gives

.. math::

   \frac{\mathrm{d}I}{\mathrm{d}s} = -(\mu_a + \mu_s)\,I(s,
   \hat{\boldsymbol{\Omega}}) + \frac{\mu_a + \mu_s}{4\pi}\int_{4\pi}
   p(\hat{\boldsymbol{\Omega}}, \hat{\boldsymbol{\Omega}}')\,
   I(s, \hat{\boldsymbol{\Omega}}')\,\mathrm{d}\Omega',

where the derivative is taken along the direction of propagation:
:math:`\mathrm{d}I/\mathrm{d}s = \hat{\boldsymbol{\Omega}}\cdot\nabla I`.

In plane-parallel geometry, :math:`\mathrm{d}s = \mathrm{d}z/\mu`. Integrating
over the azimuth removes the :math:`\varphi` dependence and introduces the
azimuth-averaged phase function

.. math::

   p_0(\mu, \mu') = \frac{1}{2\pi}\int_0^{2\pi}\!\!\mathrm{d}\varphi'
   \int_0^{2\pi}\!\!\mathrm{d}\varphi\; p(\mu, \varphi, \mu', \varphi'),
   \qquad \frac{1}{2}\int_{-1}^{1} p_0(\mu, \mu')\,\mathrm{d}\mu' = \omega_0 .

It is noted :math:`p` from now on (it can be expanded on Legendre
polynomials). With the **optical depth** :math:`\tau = (\mu_a + \mu_s)\,z`:

.. math::
   :label: ls-rte-slab

   \mu\,\frac{\mathrm{d}I}{\mathrm{d}\tau} = -I(\tau, \mu)
   + \frac{1}{2}\int_{-1}^{1} p(\mu, \mu')\,I(\tau, \mu')\,\mathrm{d}\mu' .

Flux conservation
~~~~~~~~~~~~~~~~~

Multiplying :eq:`ls-rte-slab` by :math:`2\pi` and integrating over
:math:`\mu` gives

.. math::

   \frac{\mathrm{d}F}{\mathrm{d}z} = 2\pi(\mu_a + \mu_s)(\omega_0 - 1)
   \int_{-1}^{1} I(z, \mu)\,\mathrm{d}\mu .

The net flux is conserved (:math:`\mathrm{d}F/\mathrm{d}z = 0`) only when
:math:`\omega_0 = 1`, i.e. without absorption.

Reduced and diffuse intensities
-------------------------------

The specific intensity is split into two parts, :math:`I = I_r + I_d`.

The **reduced incident intensity** :math:`I_r` is the part of the incident
beam that has been neither absorbed nor scattered. It keeps its collimated
form and follows the Beer-Lambert law,
:math:`\mathrm{d}I_r/\mathrm{d}s = -(\mu_a + \mu_s)\,I_r`. For a collimated
irradiance :math:`F_0` at normal incidence,

.. math::

   I_r(\tau, \mu) = \frac{F_0}{2\pi}\,e^{-\tau/\mu}\,\delta(\mu - 1),

where :math:`\delta(\mu - 1)` is a Dirac distribution on :math:`[-1, 1]`
normalised so that :math:`\int_{-1}^{1}\delta(\mu-1)\,\mathrm{d}\mu = 1`. One
can check that :math:`2\pi\int_0^1 I_r(0, \mu)\,\mu\,\mathrm{d}\mu = F_0`.

The **diffuse intensity** :math:`I_d` obeys the RTE with a source term due
to the scattering of the reduced intensity:

.. math::
   :label: ls-rte-diffuse

   \mu\,\frac{\mathrm{d}I_d}{\mathrm{d}\tau} = -I_d
   + \frac{1}{2}\int_{-1}^{1} p(\mu, \mu')\,I_d(\tau, \mu')\,\mathrm{d}\mu'
   + \frac{F_0}{4\pi}\,e^{-\tau}\,p(\mu, 1).

When no diffuse light enters the layer, the boundary conditions are simple:

.. math::

   I_d(\tau = 0, \mu > 0) = 0, \qquad I_d(\tau = \tau_d, \mu < 0) = 0,

with :math:`\tau_d = (\mu_a + \mu_s)\,d` the optical thickness of the layer.

First-order solution
--------------------

Equation :eq:`ls-rte-diffuse` reads
:math:`\mu\,\mathrm{d}I_d/\mathrm{d}\tau = -I_d + S(\tau, \mu)`, where the
source term :math:`S` contains both integral terms. Its formal solution,
with the boundary conditions above, is

.. math::

   I_d(\tau, \mu > 0) = e^{-\tau/\mu}\int_0^{\tau}
   \frac{S(u, \mu)}{\mu}\,e^{u/\mu}\,\mathrm{d}u, \qquad
   I_d(\tau, \mu < 0) = -e^{-\tau/\mu}\int_{\tau}^{\tau_d}
   \frac{S(u, \mu)}{\mu}\,e^{u/\mu}\,\mathrm{d}u .

Since :math:`S` depends on :math:`I_d`, this is not a solution in general.
In the **first-order** (single scattering) approximation, the scattering of
the diffuse light is neglected in the source term:
:math:`S(\tau, \mu) \approx \frac{F_0}{4\pi}\,e^{-\tau}\,p(\mu, 1)`. The
integrals can then be computed. The diffuse reflectance
:math:`R_{d0} = -2\pi\int_{-1}^{0} I_d(0, \mu)\,\mu\,\mathrm{d}\mu / F_0`
and transmittance
:math:`T_{d0} = 2\pi\int_{0}^{1} I_d(\tau_d, \mu)\,\mu\,\mathrm{d}\mu / F_0`
for normal incidence are:

.. math::

   R_{d0} = \frac{1}{2}\int_{-1}^{0}\frac{\mu\,p(\mu, 1)}{1 - \mu}
   \left(e^{\tau_d(1/\mu - 1)} - 1\right)\mathrm{d}\mu, \qquad
   T_{d0} = \frac{1}{2}\int_{0}^{1}\frac{\mu\,p(\mu, 1)}{1 - \mu}
   \left(e^{-\tau_d} - e^{-\tau_d/\mu}\right)\mathrm{d}\mu .

These expressions hold when the diffuse light is weak compared with the
collimated light: absorbing media (:math:`\omega_0 < 0.9`) or thin layers
(:math:`\tau_d < 0.4`).

.. admonition:: Exercise

   1. Check that :math:`R_{d0}` and :math:`T_{d0}` are positive.
   2. Compute them numerically for isotropic scattering
      (:math:`p = \omega_0`) and compare with the exact DOM solution of
      :doc:`02_discrete_ordinates_diffusion` as :math:`\tau_d` increases.
