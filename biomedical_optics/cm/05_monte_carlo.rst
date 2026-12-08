CM5 · Monte Carlo simulation of photon transport
================================================

.. admonition:: Learning objectives
   :class: objectives

   - Understand the principle of the Monte Carlo method for photon transport.
   - Sample a free path length and a scattering angle.
   - Know the photon weight technique and Russian roulette.
   - Know the reference codes (MCML, mcxyz, MCmatlab, MCX).

Slides of this lecture: `CM5 slides <../slides/cm05/index.html>`__.

The diffusion approximation of :doc:`04_rte_diffusion` gives fast,
analytical results, but it fails close to sources, at high absorption and in
complex geometries. The **Monte Carlo method** solves the radiative
transfer equation without approximation, by simulating the random walks of
a large number of photons. It is the reference method of tissue optics: it
is used to validate the other models, to design instruments and to plan
light-based treatments. This session presents the algorithm used by most
codes, from MCML (Wang and Jacques, 1995) to the GPU code MCX used in
:doc:`../tp/tp2_monte_carlo_3d`.

Principle
---------

Light as a random walk
~~~~~~~~~~~~~~~~~~~~~~

In a scattering medium, each photon follows a random path: it travels a
random distance, is scattered in a random direction, travels again, and so
on, until it is absorbed or leaves the tissue. The probabilities of each
step are known from CM2 and CM3:

- the distance between two interactions follows the exponential law
  :math:`p(s) = \mu_t\, e^{-\mu_t s}` (eq. :eq:`free_path` of CM3);
- at each interaction, the photon is absorbed with probability
  :math:`\mu_a/\mu_t` and scattered with probability :math:`\mu_s/\mu_t`;
- the scattering angle follows the phase function, usually the
  Henyey-Greenstein function.

Simulating many such random walks and **counting** where the photons are
absorbed, where they leave the tissue and how long their paths are gives
the solution of the RTE, with a statistical error that decreases as the
number of photons increases. No assumption is made on the radiance, the
geometry or the optical properties, which can vary in space.

.. figure:: ../figures/cm05_paths.png
   :width: 70%

   Paths of four photon packets launched at the origin in a scattering
   medium. Each dot is an interaction. One packet leaves the tissue through
   the surface; the others are still travelling at the edge of the figure.

Sampling a random variable
~~~~~~~~~~~~~~~~~~~~~~~~~~

The computer provides random numbers :math:`\xi` uniformly distributed in
:math:`[0, 1)`. To draw a variable :math:`x` with probability density
:math:`p(x)`, one uses the **inversion of the cumulative distribution
function** :math:`F(x) = \int_{-\infty}^{x} p(x')\,\mathrm{d}x'`:

.. math::

   x = F^{-1}(\xi).

Since :math:`F` goes from 0 to 1 and is increasing, :math:`x` has the right
distribution. For the step size, :math:`F(s) = 1 - e^{-\mu_t s}`, and
because :math:`1 - \xi` is also uniform:

.. math::
   :label: step

   s = -\frac{\ln \xi}{\mu_t}.

For the Henyey-Greenstein phase function, the inversion is also analytical:

.. math::
   :label: hg_sampling

   \cos\theta = \frac{1}{2g}\left[1 + g^2 -
   \left(\frac{1 - g^2}{1 - g + 2g\xi}\right)^2\right]
   \quad (g \neq 0),
   \qquad \cos\theta = 2\xi - 1 \quad (g = 0).

The azimuthal angle is uniform: :math:`\psi = 2\pi\xi`.

.. figure:: ../figures/cm05_sampling.png
   :width: 100%

   Sampling by inversion. Left: a uniform random number :math:`\xi` is
   mapped onto the step size through the inverse of the cumulative
   distribution. Centre: histogram of :math:`10^5` steps drawn with
   :eq:`step` and the exponential law. Right: histograms of
   :math:`\cos\theta` drawn with :eq:`hg_sampling` and the
   Henyey-Greenstein density.

The algorithm
-------------

Photon packets and weights
~~~~~~~~~~~~~~~~~~~~~~~~~~

Simulating individual photons wastes most of the computation: a photon
absorbed at the first interaction contributes almost nothing. Codes
therefore propagate **photon packets** carrying a **weight** :math:`W`,
initially 1. At each interaction, instead of deciding randomly whether the
whole packet is absorbed, the packet deposits the fraction
:math:`\mu_a/\mu_t` of its weight and continues with the rest:

.. math::
   :label: weight

   \Delta W = W\,\frac{\mu_a}{\mu_t},
   \qquad
   W \leftarrow W - \Delta W = W\,\frac{\mu_s}{\mu_t}.

This is an example of **variance reduction**: the result has the same mean
as the analog simulation, with less noise.

Steps of the algorithm
~~~~~~~~~~~~~~~~~~~~~~

.. figure:: ../figures/cm05_flowchart.png
   :width: 75%

   Flowchart of the MCML algorithm for one photon packet. The loop is
   repeated for :math:`N` packets.

1. **Launch.** The packet enters the tissue at the surface, with weight
   :math:`W = 1 - R_{sp}`, where :math:`R_{sp} = [(n_0 - n_1)/(n_0 + n_1)]^2`
   is the specular reflectance of CM1. Its direction is given by its
   **direction cosines** :math:`(u_x, u_y, u_z)`, initially
   :math:`(0, 0, 1)` for a normal beam.
2. **Step.** Draw a step :math:`s` with :eq:`step`.
3. **Boundary.** If the step crosses a boundary, the packet is moved to the
   boundary. The Fresnel reflectance :math:`R(\theta_i)` is computed (CM1).
   A random number decides whether the packet is reflected back inside, or
   leaves the tissue (its weight is then added to the diffuse reflectance
   or transmittance). The rest of the step is used after the reflection.
   In layered media, the packet can also be refracted into the next layer.
4. **Move.** Otherwise, the packet moves by :math:`s` along its direction.
5. **Absorb.** Deposit :math:`\Delta W` from :eq:`weight` in the grid
   element containing the packet.
6. **Scatter.** Draw :math:`\cos\theta` with :eq:`hg_sampling` and
   :math:`\psi = 2\pi\xi`, and rotate the direction. In terms of the old
   direction cosines (MCML):

   .. math::

      u_x' = \frac{\sin\theta\,(u_x u_z\cos\psi - u_y\sin\psi)}
                  {\sqrt{1 - u_z^2}} + u_x\cos\theta,
      \quad
      u_y' = \frac{\sin\theta\,(u_y u_z\cos\psi + u_x\sin\psi)}
                  {\sqrt{1 - u_z^2}} + u_y\cos\theta,

   .. math::

      u_z' = -\sin\theta\cos\psi\,\sqrt{1 - u_z^2} + u_z\cos\theta,

   with special formulas when the packet travels almost along :math:`z`
   (:math:`\lvert u_z\rvert \approx 1`).
7. **Terminate.** A packet is never completely absorbed by :eq:`weight`.
   When its weight falls below a threshold (typically :math:`10^{-4}`),
   **Russian roulette** decides its fate: with probability :math:`1/m`
   (:math:`m = 10`), the packet survives with weight :math:`mW`; otherwise
   it dies. Energy is conserved on average, and the simulation ends.

Then go back to step 2. When the packet has left the tissue or died, the
next packet is launched.

.. note::

   The algorithm uses the direction cosines :math:`u_x, u_y, u_z` rather
   than the angles, to avoid trigonometric functions in the inner loop. The
   symbols :math:`u` are used here instead of the :math:`\mu_x, \mu_y,
   \mu_z` of the MCML manual, to avoid any confusion with the optical
   coefficients.

Scoring
-------

The quantities of interest are accumulated (**scored**) during the
simulation:

- **Absorbed energy** :math:`A(\mathbf{r})`: sum of the deposited weights
  :math:`\Delta W` in each element of a spatial grid, divided by the
  element volume and by :math:`N`. The **fluence** follows from
  :math:`\Phi = A/\mu_a`.
- **Diffuse reflectance and transmittance**: weights of the packets leaving
  the tissue, as a function of the exit position :math:`\rho` and angle;
  :math:`R(\rho)` is obtained by dividing by the area of each annulus.
- **Path length** and **time of flight**: the total path :math:`\ell` of
  each detected packet gives the time :math:`t = \ell/c`, hence the TPSF of
  CM4, and the mean path length gives the differential path length factor
  (DPF) of CM2.

Energy conservation is a useful check: :math:`R_{sp} + R_d + T_d + A = 1`,
where :math:`A` is the total absorbed fraction.

.. figure:: ../figures/cm05_fluence_map.png
   :width: 70%

   Fluence in a semi-infinite tissue illuminated by a pencil beam
   (:math:`\mu_a = 0.01\ \text{mm}^{-1}`, :math:`\mu_s = 10\
   \text{mm}^{-1}`, :math:`g = 0.9`, :math:`10^5` packets), computed from
   the absorbed energy. Light spreads in a bulb a few millimetres wide and
   deep around the entry point; the contours are spaced by a factor of
   ten.

Statistical noise and cost
--------------------------

Each scored quantity is an average over :math:`N` independent packets. By
the central limit theorem, its relative standard deviation decreases as

.. math::

   \frac{\sigma}{\langle X \rangle} \propto \frac{1}{\sqrt{N}}.

Dividing the noise by 10 requires 100 times more packets. Quantities that
few packets contribute to (reflectance far from the source, deep fluence,
a small detector) are much noisier than global ones, such as the total
diffuse reflectance.

.. figure:: ../figures/cm05_noise.png
   :width: 60%

   Relative standard deviation of two quantities estimated from :math:`N`
   packets. Both follow :math:`1/\sqrt{N}`, but the reflectance in a 1 mm
   wide ring at 5 mm from the source is ten times noisier than the total
   diffuse reflectance.

The cost depends on the number of interactions per packet, about
:math:`\mu_s/\mu_a` before the weight becomes small: :math:`10^3` to
:math:`10^4` in tissue in the near infrared. A simulation of :math:`10^6`
packets in a single-thread C code takes from minutes to hours.

Two approaches reduce this time:

- **Parallel computing**: packets are independent, so the method is
  perfectly parallel. On a graphics card, **MCX** (Fang and Boas, 2009)
  propagates thousands of packets at once and is 100 to 1000 times faster
  than a CPU code. **MCX Cloud** runs MCX on remote GPUs from a web browser,
  with no installation (:doc:`../tp/tp2_monte_carlo_3d`).
- **Variance reduction** and **scaling**: photon weights, roulette, and
  "white" Monte Carlo, where one simulation without absorption is rescaled
  for any :math:`\mu_a` using the path length of each packet
  (:math:`W = e^{-\mu_a \ell}`).

Validation
----------

*Going further: this section is not covered in class.*

A new Monte Carlo code is validated against:

- **analytical limits**: Beer-Lambert attenuation of the unscattered light,
  :math:`e^{-\mu_t z}`; the diffusion solutions of CM4 far from the source
  (figure in :doc:`04_rte_diffusion`);
- **reference codes**: the tables of MCML (Wang, Jacques and Zheng, 1995)
  for layered media, for instance total diffuse reflectance and
  transmittance of a slab;
- **energy conservation** (see above).

Reference codes
---------------

*Going further: this section is not covered in class.*

.. list-table::
   :header-rows: 1
   :widths: 20 50 30

   * - Code
     - Geometry and features
     - Language
   * - mc321, tiny_mc
     - Infinite or semi-infinite homogeneous medium; a few dozen lines;
       ideal to learn.
     - C
   * - MCML
     - Layered media, cylindrical symmetry; the historical reference.
     - C
   * - mcxyz
     - 3D voxel grid of tissue types.
     - C
   * - MCmatlab
     - 3D voxels, fluorescence, heat diffusion; graphical outputs.
     - MATLAB (C core)
   * - MCX, MCX Cloud
     - 3D voxels, time-resolved, very fast on GPU; Python (pmcx) and MATLAB
       (MCXLAB) interfaces.
     - CUDA / OpenCL

You will write a simple code in :doc:`../tp/tp1_monte_carlo` and use MCX
Cloud in :doc:`../tp/tp2_monte_carlo_3d`.

Summary
-------

- Monte Carlo solves the RTE statistically by simulating the random walks
  of photon packets, with no approximation on the geometry or the radiance.
- Random variables are drawn by inversion of their cumulative distribution:
  :math:`s = -\ln\xi/\mu_t`, and an analytical formula for the
  Henyey-Greenstein angle.
- Packets carry a weight, reduced by :math:`\mu_a/\mu_t` at each
  interaction; Russian roulette ends them without bias.
- Absorbed energy, fluence, reflectance, transmittance and path lengths are
  scored during the simulation.
- The noise decreases as :math:`1/\sqrt{N}`; GPUs (MCX) make large 3D
  simulations practical.

Self-assessment questions
-------------------------

1. Show that :math:`s = -\ln\xi/\mu_t` has the density
   :math:`\mu_t e^{-\mu_t s}` when :math:`\xi` is uniform in :math:`(0, 1]`.
2. In a tissue with :math:`\mu_a = 0.01\ \text{mm}^{-1}` and
   :math:`\mu_s = 10\ \text{mm}^{-1}`, how many interactions does a packet
   undergo before its weight falls below :math:`10^{-4}`?
3. A simulation of :math:`10^5` packets gives :math:`R(\rho = 10\
   \text{mm})` with 20 % noise. How many packets are needed for 2 %?
4. Why is the Russian roulette unbiased?

.. solution::

   1. :math:`P(s > x) = P(-\ln\xi > \mu_t x) = P(\xi < e^{-\mu_t x}) =
      e^{-\mu_t x}`. The cumulative distribution is :math:`1 - e^{-\mu_t
      x}`; its derivative is :math:`\mu_t e^{-\mu_t x}`.
   2. After :math:`k` interactions, :math:`W = (\mu_s/\mu_t)^k`. With
      :math:`\mu_s/\mu_t = 10/10.01`, :math:`k = \ln(10^{-4})/\ln(0.999) \approx
      9200` interactions, if the packet stays in the tissue.
   3. The noise must be divided by 10, hence :math:`N` multiplied by 100:
      :math:`10^7` packets.
   4. A packet of weight :math:`W` becomes :math:`mW` with probability
      :math:`1/m` and 0 otherwise. Its expected weight after the roulette is
      :math:`mW/m + 0 = W`: on average, no energy is created or lost.

Further reading
---------------

- Wang & Wu, chapter 3.
- L. Wang, S. L. Jacques, L. Zheng, "MCML: Monte Carlo modeling of light
  transport in multi-layered tissues", *Comput. Methods Programs Biomed.*
  47, 131 (1995), and the MCML manual (see :doc:`../resources`).
- Q. Fang, D. A. Boas, "Monte Carlo simulation of photon migration in 3D
  turbid media accelerated by graphics processing units", *Opt. Express*
  17, 20178 (2009).
- mc321.c and tiny_mc.c on the OMLC website.
- Lab sessions :doc:`../tp/tp1_monte_carlo` and
  :doc:`../tp/tp2_monte_carlo_3d`.
