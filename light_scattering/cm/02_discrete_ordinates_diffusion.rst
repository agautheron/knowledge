Lecture 2 · Discrete ordinates and diffusion approximation
==========================================================

.. admonition:: Learning objectives
   :class: objectives

   - Discretise the RTE with a Gauss quadrature and write it as a linear
     system of differential equations.
   - Solve this system by an eigenvalue decomposition.
   - Set the boundary conditions with and without index matching.
   - Know the assumptions and the boundary conditions of the diffusion
     approximation.

The starting point is the equation of the diffuse intensity in a slab
(see :doc:`01_radiative_transfer`):

.. math::

   \mu\,\frac{\mathrm{d}I_d}{\mathrm{d}\tau} = -I_d
   + \frac{1}{2}\int_{-1}^{1} p(\mu, \mu')\,I_d(\tau, \mu')\,\mathrm{d}\mu'
   + \frac{F_0}{4\pi}\,e^{-\tau}\,p(\mu, 1).

For isotropic scattering, :math:`p(\mu, \mu') = \omega_0`.

Discrete ordinates method
-------------------------

Gauss quadrature
~~~~~~~~~~~~~~~~

The discrete ordinates method (DOM) represents :math:`I_d(\tau, \mu)` by its
values at :math:`2N` directions :math:`\mu_j`. They are chosen to evaluate
the scattering integral as accurately as possible with few points: the
**Gauss-Legendre quadrature**

.. math::

   \int_{-1}^{1} f(x)\,\mathrm{d}x \approx \sum_{j} a_j\,f(x_j),

where the :math:`x_j` are the :math:`2N` roots of the Legendre polynomial
:math:`P_{2N}`, and the weights (Christoffel numbers) are

.. math::

   a_j = \frac{2}{(1 - x_j^2)\,P_{2N}'(x_j)^2} .

The quadrature follows from the Lagrange interpolation of :math:`f` on the
nodes :math:`x_j`. It is exact for polynomials of degree up to
:math:`4N - 1`. The roots are symmetric, so the indices are taken from
:math:`-N` to :math:`N` (without 0), with :math:`\mu_{-j} = -\mu_j`.

Matrix form
~~~~~~~~~~~

Writing the RTE at each :math:`\mu_i` gives :math:`2N` coupled ordinary
differential equations:

.. math::

   \frac{\mathrm{d}I_d(\tau, \mu_i)}{\mathrm{d}\tau}
   + \frac{I_d(\tau, \mu_i)}{\mu_i}
   - \sum_j \frac{a_j\,p(\mu_i, \mu_j)}{2\mu_i}\,I_d(\tau, \mu_j)
   = \frac{F_0}{4\pi}\,\frac{p(\mu_i, 1)}{\mu_i}\,e^{-\tau},

that is, in matrix form,

.. math::

   \frac{\mathrm{d}\mathbf{I}}{\mathrm{d}\tau} + \mathbf{S}\,\mathbf{I}
   = \mathbf{B}\,e^{-\tau},

with

.. math::

   S_{ii} = \frac{1}{\mu_i} - \frac{a_i\,p(\mu_i, \mu_i)}{2\mu_i}, \qquad
   S_{ij} = -\frac{a_j\,p(\mu_i, \mu_j)}{2\mu_i}, \qquad
   B_i = \frac{F_0}{4\pi}\,\frac{p(\mu_i, 1)}{\mu_i} .

Solution
~~~~~~~~

The system is linear with constant coefficients.

- **Particular solution**: :math:`\mathbf{I}_p = \mathbf{A}\,e^{-\tau}`, with
  :math:`\mathbf{A} = (\mathbf{S} - \mathbf{1})^{-1}\mathbf{B}`.
- **Homogeneous solution**: looking for
  :math:`\mathbf{I}_c = \mathbf{X}\,e^{-\lambda\tau}` gives the eigenvalue
  problem :math:`\mathbf{S}\mathbf{X} = \lambda\mathbf{X}`. The homogeneous
  solution is a combination of the :math:`2N` eigenvectors
  :math:`\mathbf{X}^{\langle n\rangle}`.

The diffuse intensity is therefore

.. math::

   \mathbf{I}(\tau) = \sum_{n} C_n\,\mathbf{X}^{\langle n\rangle}
   e^{-\lambda_n\tau} + \mathbf{A}\,e^{-\tau},

and the :math:`2N` scalar coefficients :math:`C_n` are given by the boundary
conditions.

Boundary conditions
-------------------

Slab with index matching
~~~~~~~~~~~~~~~~~~~~~~~~

Without diffuse light entering the layer:

.. math::

   \sum_n C_n X_{i,n} + A_i = 0 \quad (i > 0,\ \tau = 0), \qquad
   \sum_n C_n X_{i,n}\,e^{-\lambda_n\tau_d} + A_i\,e^{-\tau_d} = 0
   \quad (i < 0,\ \tau = \tau_d).

These :math:`2N` equations form a single linear system whose unknown is the
vector :math:`\mathbf{C}`.

Semi-infinite medium with index matching
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The intensity must remain bounded as :math:`\tau \to \infty`: the
eigenvectors with negative eigenvalues are removed. Only :math:`N`
coefficients remain, given by the :math:`N` conditions at :math:`\tau = 0`.

Without index matching: Fresnel reflections
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In general the scattering layer (medium 2) has a refractive index different
from the media in front (1) and behind (3). Part of the diffuse light is
reflected back into the layer at each interface:

.. math::

   I_d(0, \mu > 0) = R_{21}(\mu)\,I_d(0, -\mu), \qquad
   I_d(\tau_d, \mu < 0) = R_{23}(\mu)\,I_d(\tau_d, -\mu),

where :math:`R_{21}` and :math:`R_{23}` are the Fresnel reflectances seen
from inside the layer. Note that :math:`R_{21}(\mu) \neq R_{12}(\mu)`. When
the layer has the higher index, **total internal reflection** occurs beyond
the critical angle. At the front interface, for :math:`i > 0`, the condition
becomes

.. math::

   \sum_n C_n \left(X_{i,n} - R_{21}(\mu_i)\,X_{-i,n}\right)
   = R_{21}(\mu_i)\,A_{-i} - A_i,

and similarly at the back interface. The reflection of the collimated beam
at the back interface can also be included in the particular solution.

.. note::

   The DOM is implemented and compared with the diffusion approximation in
   the chapters :doc:`../../transfert_radiatif/dom/index` of the
   :doc:`../../transfert_radiatif/index` course (in French), with and without
   fluorescence.

Diffusion approximation
-----------------------

In a **highly scattering and weakly absorbing** medium
(:math:`\mu_a \ll \mu_s(1-g)`), far from sources and boundaries, the
intensity is almost isotropic. It is then expanded to first order in
:math:`\mu`:

.. math::

   I(z, \mu) \approx \frac{1}{4\pi}\left(\Phi(z) + 3\,F(z)\,\mu\right),

where :math:`\Phi = 2\pi\int_{-1}^{1} I\,\mathrm{d}\mu` is the fluence rate
and :math:`F` the net flux. Taking the zeroth and first moments of the RTE
gives Fick's law and a diffusion equation:

.. math::

   F = -D\,\frac{\mathrm{d}\Phi}{\mathrm{d}z}, \qquad
   D = \frac{1}{3(\mu_a + \mu_s')}, \qquad
   D\,\frac{\mathrm{d}^2\Phi}{\mathrm{d}z^2} - \mu_a\,\Phi = -S,

with the reduced scattering coefficient :math:`\mu_s' = \mu_s(1-g)` and
:math:`S` the source term due to the collimated beam.

Boundary conditions
~~~~~~~~~~~~~~~~~~~

The exact condition (no diffuse light entering the medium) cannot be met by
an intensity linear in :math:`\mu`. It is replaced by a condition on the
**incoming flux**: at :math:`z = 0`,

.. math::

   F^+(0) = 2\pi\int_0^1 I\,\mu\,\mathrm{d}\mu
   = \frac{\Phi(0)}{4} + \frac{F(0)}{2} = 0
   \quad\Longrightarrow\quad \Phi(0) - 2D\,\frac{\mathrm{d}\Phi}{\mathrm{d}z}(0) = 0 .

Without index matching, the incoming flux equals the fraction of the
outgoing flux reflected by the interface. The condition keeps the same form
with :math:`2D` replaced by :math:`2AD`, where :math:`A \geq 1` depends on
the relative refractive index through the angular moments of the Fresnel
reflectance. This condition is often approximated by a **Dirichlet**
condition, :math:`\Phi = 0`, on an *extrapolated boundary* located at
:math:`z = -2AD`.

.. note::

   The derivation of the diffusion approximation, its solutions (dipole
   method, Kienle method) and its validity are detailed in
   :doc:`../../transfert_radiatif/da/index` (in French).
