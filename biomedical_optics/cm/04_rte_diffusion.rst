CM4 · Radiative transfer equation and diffusion approximation
=============================================================

.. note::

   **Status: outline.** The detailed content of this session has not been
   written yet. The outline below is the plan to follow.

.. fr:: Objectifs de la séance

   - Établir l'équation du transfert radiatif (ETR) par un bilan de photons.
   - Dériver l'approximation de la diffusion et en connaître les conditions de validité.
   - Utiliser les solutions en milieu infini et semi-infini (sources images, réflectance résolue spatialement).
   - Définir :math:`\mu_\text{eff}` et la profondeur de pénétration.

Planned outline
---------------

1. **Radiometric quantities**

   - Radiance :math:`L(\mathbf{r},\hat{s},t)`, fluence rate :math:`\Phi`,
     flux vector :math:`\mathbf{J}`.

2. **Radiative transfer equation**

   - Photon balance in a small cylinder: transport, absorption, out-
     scattering, in-scattering, source.
   - Time-domain, frequency-domain and steady-state forms.

3. **Diffusion approximation**

   - P1 expansion of the radiance, Fick's law :math:`\mathbf{J} =
     -D\nabla\Phi` with :math:`D = 1/[3(\mu_a+\mu_s')]`.
   - Diffusion equation; validity: :math:`\mu_s' \gg \mu_a`, distances
     larger than a few :math:`\ell^*`.

4. **Solutions**

   - Infinite medium, point source: :math:`\Phi(r) = e^{-\mu_\text{eff}
     r}/(4\pi D r)`.
   - Boundary conditions (extrapolated boundary), semi-infinite medium and
     dipole source (Farrell, Patterson and Wilson, 1992).
   - Spatially resolved diffuse reflectance :math:`R(\rho)`; time-resolved
     reflectance.

5. **Limits**

   - Failure near sources and boundaries, in low-scattering regions
     (cerebrospinal fluid) and at high absorption; motivation for Monte
     Carlo (CM5).

Resources
---------

- Detailed derivations are already available in the course
  :doc:`../../transfert_radiatif/index` (in French):
  :doc:`../../transfert_radiatif/base/01_etablissement_etr`,
  :doc:`../../transfert_radiatif/da/03_approximation_diffusion`,
  :doc:`../../transfert_radiatif/da/04_da_1d_dipoles_sans_fluo`.
- Wang & Wu, chapters 4 and 5.
- T. J. Farrell, M. S. Patterson, B. Wilson, Med. Phys. 19, 879 (1992).
