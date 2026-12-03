CM3 · Scattering
================

.. fr:: Objectifs de la séance

   - Définir le coefficient de diffusion, la fonction de phase et le facteur
     d'anisotropie :math:`g`.
   - Comprendre pourquoi le coefficient de diffusion réduit
     :math:`\mu_s' = \mu_s(1-g)` est la grandeur pertinente aux grandes
     profondeurs.
   - Connaître les régimes de Rayleigh et de Mie et le lien entre taille des
     diffuseurs, anisotropie et dépendance spectrale.
   - Savoir utiliser la loi de puissance :math:`\mu_s' = a(\lambda/500\,
     \text{nm})^{-b}` décrivant les tissus.

Origin of scattering in tissue
------------------------------

Scattering is caused by **spatial fluctuations of the refractive index**. In
tissue, the background (cytoplasm, interstitial fluid) has
:math:`n \approx 1.35`, while cell components have higher indices:

.. list-table::
   :header-rows: 1
   :widths: 40 30 30

   * - Structure
     - Typical size
     - Refractive index
   * - Membranes, collagen fibrils
     - 10 to 100 nm (thickness, diameter)
     - 1.43 to 1.48
   * - Mitochondria, lysosomes
     - 0.5 to 2 µm
     - 1.38 to 1.41
   * - Nuclei
     - 5 to 10 µm
     - 1.38 to 1.40
   * - Collagen fibres
     - 1 to 10 µm (diameter)
     - 1.43 to 1.47
   * - Lipid droplets, adipocytes
     - 1 to 100 µm
     - 1.46 to 1.48

Since the index contrast is small (:math:`m = n_\text{sphere}/n_\text{medium}
\approx 1.02` to :math:`1.1`) and structures exist at all scales,
scattering in tissue is **strong, mostly forward, and slowly varying with
wavelength**.

.. figure:: ../figures/cm03_scattering_regimes.png
   :width: 100%

   Scattering regimes as a function of the size parameter
   :math:`x = \pi d\, n_\text{med}/\lambda` at 800 nm, and size ranges of
   the main tissue structures. Most cell components are in the Mie regime;
   only the smallest structures (membranes, collagen fibrils) approach the
   Rayleigh regime.

The scattering coefficient
--------------------------

As for absorption, a population of scatterers of number density
:math:`\rho` and **scattering cross-section** :math:`\sigma_s` defines

.. math::

   \mu_s = \rho\, \sigma_s \quad (\text{cm}^{-1}),

the **probability of scattering per unit length**. Its inverse
:math:`\ell_s = 1/\mu_s` is the **scattering mean free path**.

The **total attenuation coefficient** and the **single-scattering albedo** are

.. math::

   \mu_t = \mu_a + \mu_s, \qquad a = \frac{\mu_s}{\mu_t}.

The path length :math:`s` of a photon between two interactions follows an
exponential distribution:

.. math::
   :label: free_path

   p(s) = \mu_t\, e^{-\mu_t s}, \qquad \langle s \rangle = \frac{1}{\mu_t}.

This distribution is the starting point of Monte Carlo simulation
(:doc:`05_monte_carlo`). The intensity of unscattered (ballistic) light
follows the Beer-Lambert law with :math:`\mu_t`:
:math:`I_\text{ball}(z) = I_0 e^{-\mu_t z}`.

The phase function and the anisotropy
-------------------------------------

The **phase function** :math:`p(\hat{s}, \hat{s}')` is the probability
density that a photon travelling in direction :math:`\hat{s}` is scattered
into direction :math:`\hat{s}'`. In an isotropic medium it depends only on
the scattering angle :math:`\theta`, with :math:`\cos\theta = \hat{s}\cdot
\hat{s}'`. It is normalised over the sphere:

.. math::

   \int_{4\pi} p(\cos\theta)\, \mathrm{d}\Omega = 2\pi \int_{-1}^{1}
   p(\cos\theta)\, \mathrm{d}(\cos\theta) = 1.

The **anisotropy factor** is the mean cosine of the scattering angle:

.. math::

   g = \langle \cos\theta \rangle = 2\pi \int_{-1}^{1} \cos\theta\,
   p(\cos\theta)\, \mathrm{d}(\cos\theta).

- :math:`g = 0`: isotropic scattering (or symmetric between forward and
  backward);
- :math:`g \to 1`: strongly forward scattering;
- :math:`g < 0`: mostly backward scattering (rare in tissue).

In soft tissue, :math:`g \approx 0.8` to :math:`0.95`: most scattering events
deviate the photon by only a few tens of degrees.

The Henyey-Greenstein phase function
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The phase function of tissue is usually approximated by the
**Henyey-Greenstein** (HG) function, originally introduced for interstellar
dust:

.. math::
   :label: hg

   p_\text{HG}(\cos\theta) = \frac{1}{4\pi}\,
   \frac{1 - g^2}{\left(1 + g^2 - 2g\cos\theta\right)^{3/2}}.

It has a single parameter, :math:`g`, and its mean cosine is exactly
:math:`g`. It also allows an analytical sampling of the scattering angle,
which is used in Monte Carlo codes.

.. figure:: ../figures/cm03_henyey_greenstein.png
   :width: 55%

   Henyey-Greenstein phase function for several anisotropy factors. Each
   curve is normalised to its maximum. For :math:`g = 0.9`, almost all the
   light is scattered within a few tens of degrees of the forward direction.

.. fr::

   La **fonction de phase** donne la probabilité qu'un photon soit dévié
   d'un angle :math:`\theta`. Son cosinus moyen est le **facteur
   d'anisotropie** :math:`g`. Dans les tissus, :math:`g \approx 0.9` : la
   diffusion est fortement orientée vers l'avant. La fonction de
   Henyey-Greenstein est le modèle le plus utilisé.

Reduced scattering coefficient
------------------------------

With :math:`g = 0.9`, a photon needs about :math:`1/(1-g) = 10` scattering
events to lose the memory of its initial direction. After many events, a
medium with :math:`(\mu_s, g)` behaves like a medium with **isotropic**
scattering and a smaller coefficient, the **reduced scattering
coefficient**:

.. math::
   :label: musp

   \mu_s' = \mu_s (1 - g).

This is the **similarity relation**: two media with the same :math:`\mu_a`
and the same :math:`\mu_s'` give the same diffuse light distribution, far
from sources and boundaries. The **transport mean free path**

.. math::

   \ell^* = \frac{1}{\mu_a + \mu_s'} \approx \frac{1}{\mu_s'}

is the distance after which the direction of propagation is randomised. It
is of the order of 1 mm in soft tissue.

.. figure:: ../figures/cm03_direction_memory.png
   :width: 60%

   After :math:`n` scattering events, the mean cosine between the current
   and the initial direction is :math:`g^n`. The direction is forgotten
   after about :math:`1/(1-g)` events (ticks), that is after a distance
   :math:`1/[\mu_s(1-g)] = 1/\mu_s'`.

Consequences:

- **deep** in tissue (diffuse regime), only :math:`\mu_a` and :math:`\mu_s'`
  matter, and :math:`\mu_s` and :math:`g` cannot be measured separately;
- **close** to the source (distances below :math:`\ell^*`), and for
  ballistic imaging (OCT, microscopy), :math:`\mu_s` and the shape of the
  phase function matter.

.. fr::

   Le **coefficient de diffusion réduit** :math:`\mu_s' = \mu_s(1-g)` est
   la grandeur pertinente dès que la lumière a parcouru plus de
   :math:`\ell^* \approx 1` mm : un milieu anisotrope se comporte alors
   comme un milieu isotrope de coefficient :math:`\mu_s'`. C'est cette
   grandeur, et non :math:`\mu_s`, que mesurent les techniques diffuses.

Rayleigh scattering
-------------------

When the scatterer is much smaller than the wavelength, the incident field is
uniform over the particle, which behaves as an oscillating dipole. For a
sphere of radius :math:`r`, the size parameter is

.. math::

   x = \frac{2\pi n_\text{med}\, r}{\lambda} \ll 1,

and the scattering cross-section is

.. math::
   :label: rayleigh

   \sigma_s = \frac{8\pi}{3}\, k^4 r^6
   \left( \frac{m^2 - 1}{m^2 + 2} \right)^2,
   \qquad k = \frac{2\pi n_\text{med}}{\lambda},
   \quad m = \frac{n_\text{sphere}}{n_\text{med}}.

Key features:

- :math:`\sigma_s \propto \lambda^{-4}`: blue light is scattered much more
  than red (blue sky, bluish veins);
- :math:`\sigma_s \propto r^6`: very small structures scatter very little
  individually, but they are very numerous;
- the phase function for unpolarised light is
  :math:`p(\theta) = \frac{3}{16\pi}(1 + \cos^2\theta)`, symmetric between
  forward and backward, hence :math:`g = 0`.

Mie scattering
--------------

For particles of size comparable to the wavelength (:math:`x \sim 1` to
:math:`100`), the exact solution of Maxwell's equations for a homogeneous
sphere is given by **Mie theory** (1908). The scattered field is expanded on
vector spherical harmonics, with coefficients :math:`a_n` and :math:`b_n`
computed from Bessel functions. The results are expressed by the
**scattering efficiency**

.. math::

   Q_\text{sca} = \frac{\sigma_s}{\pi r^2}

and the anisotropy :math:`g`. Numerical codes are freely available, for
instance the Python package `miepython <https://miepython.readthedocs.io/>`__
used in :doc:`../tp/tp1_mie`.

.. figure:: ../figures/cm03_mie_phase.png
   :width: 60%

   Phase functions computed with Mie theory for spheres of three diameters
   (logarithmic radial scale). The small sphere scatters almost isotropically
   (Rayleigh regime). As the size increases, scattering becomes strongly
   forward and the phase function shows lobes due to interference between
   waves scattered by different parts of the sphere.

.. figure:: ../figures/cm03_mie_size.png
   :width: 60%

   Scattering efficiency and anisotropy of a sphere (:math:`n = 1.45`) in a
   medium of index 1.35, at 800 nm, computed with miepython. Small spheres
   (grey, Rayleigh regime) scatter isotropically and very weakly. Spheres
   larger than the wavelength scatter strongly forward (:math:`g > 0.9`).

Key features:

- **small spheres** (:math:`d \lesssim \lambda/10`): Rayleigh regime,
  :math:`Q_\text{sca} \propto x^4`, :math:`g \approx 0`;
- **intermediate spheres** (:math:`d \sim \lambda`): :math:`g` increases
  quickly with size;
- **large spheres** (:math:`d \gg \lambda`): :math:`g \to 0.9` to
  :math:`0.99`, :math:`Q_\text{sca}` oscillates and tends to 2 (extinction
  paradox: the sphere removes twice its geometrical cross-section from the
  beam, half by diffraction).

The spectral dependence of scattering also depends on size: from
:math:`\lambda^{-4}` for small particles to almost flat for large ones.

.. figure:: ../figures/cm03_mie_spectra.png
   :width: 65%

   Spectral dependence of :math:`\mu_s'` for monodisperse spheres of
   different diameters, normalised at 450 nm.

Scattering spectra of tissue
----------------------------

Tissue contains scatterers of all sizes. Its reduced scattering coefficient
is well described by a **power law**:

.. math::
   :label: power_law

   \mu_s'(\lambda) = a \left( \frac{\lambda}{500\ \text{nm}} \right)^{-b},

where :math:`a` is the value of :math:`\mu_s'` at 500 nm and :math:`b` the
**scattering power**. The exponent :math:`b` is related to the mean size of
the scatterers: :math:`b \to 4` for very small scatterers (Rayleigh), and
:math:`b \to 0` for very large ones. In soft tissues, :math:`b` is typically
between 1 and 2, and :math:`\mu_s'` at 800 nm is of the order of 10 to
:math:`20\ \text{cm}^{-1}`.

A more detailed model (Jacques 2013) separates the two contributions:

.. math::

   \mu_s'(\lambda) = a' \left[ f_\text{Ray} \left(\frac{\lambda}{500\
   \text{nm}}\right)^{-4} + (1 - f_\text{Ray})
   \left(\frac{\lambda}{500\ \text{nm}}\right)^{-b_\text{Mie}} \right].

Average values of :math:`a'`, :math:`f_\text{Ray}` and :math:`b_\text{Mie}`
for many tissue types are given in tables 1 and 2 of Jacques' review; they
are used in :doc:`../td/td2_mie_anisotropy`.

.. figure:: ../figures/cm03_power_law.png
   :width: 65%

   Power law for the reduced scattering coefficient, for several scattering
   powers :math:`b` (illustrative value :math:`a = 20\ \text{cm}^{-1}`).

.. fr::

   Les petites particules (régime de **Rayleigh**) diffusent peu, de façon
   isotrope, avec une forte dépendance en :math:`\lambda^{-4}`. Les grosses
   particules (régime de **Mie**) diffusent beaucoup, vers l'avant
   (:math:`g` proche de 1), avec une faible dépendance spectrale. Les tissus
   contiennent toutes les tailles : leur :math:`\mu_s'` suit une loi de
   puissance dont l'exposant :math:`b` (entre 1 et 2 en général) renseigne
   sur la taille moyenne des diffuseurs. C'est un marqueur utilisé, par
   exemple, pour détecter des modifications des noyaux cellulaires dans les
   lésions précancéreuses.

Other aspects
-------------

- **Polarisation.** Single scattering by small particles polarises light;
  multiple scattering depolarises it after a few transport mean free paths.
  Polarisation gating (cross-polarised imaging) is used in dermatology to
  remove specular reflection and select light from the superficial layers.
- **Dependent scattering.** In dense media such as packed red blood cells,
  particles are not independent and :math:`\mu_s` is not simply proportional
  to the density.
- **Fibrous tissues** (muscle, tendon, dentin) scatter anisotropically
  depending on the fibre orientation.

Summary
-------

- :math:`\mu_s = \rho\,\sigma_s`; path lengths between events follow an
  exponential law of mean :math:`1/\mu_t`.
- The phase function describes the angular distribution of scattering; its
  mean cosine is :math:`g \approx 0.9` in tissue. The Henyey-Greenstein
  function is the standard model.
- In the diffuse regime, only :math:`\mu_s' = \mu_s(1-g)` matters.
- Small particles: Rayleigh, :math:`\lambda^{-4}`, :math:`g = 0`. Large
  particles: Mie, weak spectral dependence, :math:`g \to 1`.
- Tissue: :math:`\mu_s' = a(\lambda/500\ \text{nm})^{-b}`, with
  :math:`b \approx 1` to :math:`2`.

Further reading
---------------

- Wang & Wu, chapters 2 (Rayleigh) and 3 (Mie).
- C. F. Bohren and D. R. Huffman, *Absorption and Scattering of Light by
  Small Particles*, Wiley, 1983, the reference on Mie theory.
- S. L. Jacques, "Optical properties of biological tissues: a review",
  *Phys. Med. Biol.* 58, R37 (2013), section on scattering.
