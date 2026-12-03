II. Approximation de la diffusion
=================================

.. toctree::
   :hidden:

   03_approximation_diffusion
   04_da_1d_dipoles_sans_fluo
   05_da_1d_dipoles_avec_fluo
   06_da_2d_dipoles_sans_fluo
   07_da_2d_dipoles_avec_fluo
   08_da_2d_kienle_sans_fluo
   09_da_2d_kienle_avec_fluo

Dans un milieu fortement diffusant (:math:`\mu_s' \gg \mu_a`), loin des sources
et des interfaces, l'ETR se réduit à une équation de diffusion pour la fluence.
Le chapitre 3 établit cette approximation et ses conditions aux limites. Les
chapitres suivants la résolvent pour un milieu semi-infini éclairé par un
faisceau collimaté, avec trois méthodes de difficulté croissante, chacune sans
puis avec fluorescence.

.. list-table::
   :header-rows: 1
   :widths: 28 22 25 25

   * - Méthode
     - Géométrie
     - Sans fluorescence
     - Avec fluorescence
   * - Dipôles (images)
     - 1D : plan infini, :math:`\Phi(z)`
     - :doc:`04_da_1d_dipoles_sans_fluo`
     - :doc:`05_da_1d_dipoles_avec_fluo`
   * - Dipôles (images)
     - 2D : source ponctuelle, :math:`\Phi(\rho, z)`
     - :doc:`06_da_2d_dipoles_sans_fluo`
     - :doc:`07_da_2d_dipoles_avec_fluo`
   * - Kienle (fréquences spatiales)
     - 2D : :math:`\Phi(\rho, z)` via Fourier / Hankel
     - :doc:`08_da_2d_kienle_sans_fluo`
     - :doc:`09_da_2d_kienle_avec_fluo`

- La **méthode des dipôles** remplace la condition aux limites par une source
  image. En 1D, elle donne des expressions très simples ; en 2D, elle aboutit
  aux formules de réflectance résolue spatialement utilisées en pratique.
- La **méthode de Kienle** décompose la source en ondes planes transverses.
  Équivalente aux dipôles pour un milieu homogène, elle s'étend naturellement
  aux milieux multicouches et à l'imagerie dans le domaine des fréquences
  spatiales (SFDI).

Les limites de l'approximation de la diffusion (voisinage des sources, forte
absorption) motivent la résolution exacte de la partie :doc:`../dom/index`.

.. seealso::

   :doc:`../notations` — symboles et conventions communs à tous les chapitres.
