CM5 · Monte Carlo simulation of photon transport
================================================

.. note::

   **Status: outline.** The detailed content of this session has not been
   written yet. The outline below is the plan to follow.

.. fr:: Objectifs de la séance

   - Comprendre le principe de la méthode de Monte Carlo pour le transport de photons.
   - Savoir échantillonner une distance de libre parcours et un angle de diffusion.
   - Connaître la technique des poids de photon et la roulette russe.
   - Connaître les codes de référence (MCML, mcxyz, MCmatlab, MCX).

Planned outline
---------------

1. **Principle**

   - Light as a random walk of photon packets; the RTE solved statistically.
   - Sampling a random variable by inversion of its cumulative distribution.

2. **The algorithm**

   - Launch; step size :math:`s = -\ln\xi/\mu_t` (see CM3, eq. free_path);
     absorption by weight reduction :math:`W \leftarrow W\,\mu_s/\mu_t`.
   - Scattering: sampling the Henyey-Greenstein angle analytically, azimuth
     uniform; direction cosines update.
   - Boundaries: Fresnel reflection, internal reflection; Russian roulette
     to terminate low-weight photons.

3. **Scoring**

   - Absorbed energy, fluence, diffuse reflectance and transmittance, path
     length distributions.

4. **Statistical noise and cost**

   - Variance in :math:`1/\sqrt{N}`; GPU acceleration (MCX, and MCX Cloud
     to run it from a web browser); variance reduction.

5. **Validation**

   - Comparison with the diffusion approximation and with MCML benchmarks.

Resources
---------

- Wang & Wu, chapter 3.
- L. Wang, S. L. Jacques, MCML manual.
- mc321.c and tiny_mc.c on the OMLC website.
- Lab sessions :doc:`../tp/tp2_monte_carlo` and
  :doc:`../tp/tp3_monte_carlo_3d`.
