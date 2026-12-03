Lecture 4 · Monte Carlo simulations: main concepts
==================================================

.. admonition:: Learning objectives
   :class: objectives

   - Describe the general pattern of a Monte Carlo method.
   - Estimate the statistical uncertainty of a Monte Carlo result.
   - Explain how Monte Carlo methods simulate photon transport and why they
     serve as a reference.

Introduction
------------

**Monte Carlo** methods are a broad class of computational algorithms that
rely on repeated random sampling to obtain numerical results. An early
variant was devised in the 18th century to solve **Buffon's needle**
problem.

Monte Carlo methods vary, but they tend to follow the same pattern:

1. define a domain of possible inputs;
2. generate inputs randomly from a probability distribution over the domain;
3. perform a deterministic computation on the inputs;
4. aggregate the results.

Example: estimating π
---------------------

1. Draw a square and inscribe a quarter disc of radius 1 in it.
2. Scatter :math:`N` points uniformly over the square.
3. Count the points inside the quarter disc, i.e. at a distance less than 1
   from the origin.
4. The ratio of this count to :math:`N` estimates the ratio of the two
   areas, :math:`\pi/4`. Multiply it by 4 to estimate :math:`\pi`.

.. figure:: ../figures/ls_monte_carlo_pi.png
   :width: 100%

   Monte Carlo estimation of :math:`\pi`. Left: 2000 random points, inside
   (blue) and outside (red) the quarter disc. Right: estimates for 5
   independent runs as a function of the number of points; the dashed
   lines show one standard deviation.

Two remarks:

- if the points are **not uniformly distributed**, the approximation is
  poor;
- the approximation improves as **more points** are placed. Each point is a
  Bernoulli trial of probability :math:`\pi/4`, so the standard deviation of
  the estimate decreases as :math:`1/\sqrt{N}`. Gaining one digit of
  precision costs 100 times more points.

Use in photon transport
-----------------------

In photon transport, the local rules of propagation are expressed as
probability distributions:

- the **step size** between two interactions follows an exponential law of
  parameter :math:`\mu_t = \mu_a + \mu_s` (Beer-Lambert law);
- the **deflection angle** at each scattering event follows the phase
  function (for example Henyey-Greenstein);
- the azimuthal angle is uniform;
- at an interface, the photon is reflected or transmitted with the Fresnel
  probabilities.

The photons (or photon packets, which lose a fraction of their weight at each
interaction to account for absorption) are followed one by one, and the
quantities of interest are accumulated: fluence, reflectance, transmittance,
time of flight, path length, etc.

Monte Carlo simulation is used in many fields: biomedical imaging, radiation
therapy, photodynamic therapy, material appearance, etc. Its advantages:

- it solves the RTE **without approximation** and remains accurate in
  complex geometries (layers, inclusions, vessels);
- it gives access to **several physical quantities at the same time**.

Its drawback is the computation time: the method is statistical, so a
precise result needs many photons. GPU implementations such as MCX reduce
this time by several orders of magnitude. Monte Carlo simulations are
therefore the usual **reference** to validate deterministic methods (see
:doc:`03_internal_reflections`).

.. note::

   The algorithm (sampling by inversion, photon weight, Russian roulette)
   and a step-by-step implementation are given in the lecture
   :doc:`../../biomedical_optics/cm/05_monte_carlo` of the
   :doc:`../../biomedical_optics/index` course.

Going further
-------------

General concepts:

- W\. L. Dunn and J. K. Shultis, *Exploring Monte Carlo Methods*, Elsevier,
  2011.

Application to light transport in tissue:

- E\. D. Cashwell and C. J. Everett, *A Practical Manual on the Monte Carlo
  Method for Random Walk Problems*, Pergamon Press, 1959.
- B\. C. Wilson and G. Adam, "A Monte Carlo model for the absorption and flux
  distributions of light in tissue", *Med. Phys.* 10, 824-830 (1983).
- L\. Wang, S. L. Jacques and L. Zheng, "MCML - Monte Carlo modeling of light
  transport in multi-layered tissues", *Comput. Methods Programs Biomed.*
  47, 131-146 (1995).
- Q\. Fang and D. A. Boas, "Monte Carlo simulation of photon migration in 3D
  turbid media accelerated by graphics processing units", *Opt. Express*
  17, 20178-20190 (2009).

.. admonition:: To take away

   - Validating a code takes about ten times longer than writing it.
   - Be aware of the hyper-parameters (number of photons, simulation time,
     size of the domain) and of the assumptions of the models.
