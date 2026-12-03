III. Résolution exacte : méthode des ordonnées discrètes
========================================================

.. toctree::
   :hidden:

   10_dom_1d_sans_fluo
   11_dom_1d_avec_fluo

La méthode des ordonnées discrètes (DOM), introduite par Chandrasekhar, résout
l'ETR **sans l'approximation de la diffusion** : la direction de propagation est
discrétisée par une quadrature de Gauss, et l'ETR devient un système
différentiel linéaire résolu par décomposition en valeurs propres. Elle est
traitée ici dans un milieu plan-parallèle (1D).

- :doc:`10_dom_1d_sans_fluo` : discrétisation angulaire, formulation matricielle,
  conditions aux limites, réflectance et transmittance, convergence.
- :doc:`11_dom_1d_avec_fluo` : extension aux deux ETR couplées de la
  fluorescence, et comparaison détaillée avec l'approximation de la diffusion.

La DOM reste valable près des sources, aux interfaces et pour des absorptions
élevées, là où l'approximation de la diffusion
(:doc:`../da/03_approximation_diffusion`) échoue. Elle sert aussi de
référence pour évaluer la précision des solutions des chapitres 4 à 9.

.. seealso::

   :doc:`../notations` — symboles et conventions communs à tous les chapitres.
