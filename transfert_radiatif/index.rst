Modèles de Transfert Radiatif
=============================

.. toctree::
   :hidden:
   :maxdepth: 2

   notations
   base/index
   da/index
   dom/index

Ce cours établit l'**équation du transfert radiatif** (ETR), qui décrit la
propagation de la lumière dans un milieu absorbant et diffusant, puis présente
les principales méthodes pour la résoudre dans les tissus biologiques :
l'**approximation de la diffusion**, résolue analytiquement par la méthode des
dipôles ou par la méthode de Kienle, et la **méthode des ordonnées discrètes**
(DOM), qui résout l'ETR complète.

Chaque méthode est traitée d'abord **sans fluorescence**, puis **avec
fluorescence** : l'excitation et l'émission sont alors décrites par deux
équations couplées.

Objectifs
---------

À l'issue du cours, vous saurez :

- établir l'ETR par un bilan de photons et en déduire les grandeurs mesurables
  (fluence, flux, réflectance) ;
- dériver l'approximation de la diffusion et connaître son domaine de validité ;
- calculer la fluence et la réflectance d'un milieu semi-infini par la méthode
  des dipôles, en 1D et en 2D, en régime continu, temporel et fréquentiel ;
- utiliser la méthode de Kienle (fréquences spatiales) et la relier à la SFDI ;
- résoudre l'ETR 1D par la méthode DOM et comparer ses résultats à ceux de
  l'approximation de la diffusion ;
- étendre chacune de ces méthodes à la fluorescence.

Prérequis
---------

- Optique des milieux diffusants : coefficients :math:`\mu_a`, :math:`\mu_s`,
  facteur d'anisotropie :math:`g`, coefficient réduit :math:`\mu_s'` (voir
  par exemple les CM2 et CM3 du cours :doc:`../biomedical_optics/index`).
- Équations différentielles ordinaires et aux dérivées partielles linéaires,
  fonctions de Green.
- Transformées de Fourier et de Hankel (chapitres 8 et 9), algèbre linéaire et
  valeurs propres (chapitres 10 et 11).

Plan du cours
-------------

Les symboles communs à tous les chapitres sont définis dans la page
:doc:`notations`.

.. list-table::
   :header-rows: 1
   :widths: 30 35 35

   * - Partie
     - Sans fluorescence
     - Avec fluorescence
   * - :doc:`I. Fondements <base/index>`
     - :doc:`base/01_etablissement_etr`
     - :doc:`base/02_fluorescence_etr`
   * - :doc:`II. Approximation de la diffusion <da/index>`
     - :doc:`da/03_approximation_diffusion`
     -
   * - Dipôles, 1D
     - :doc:`da/04_da_1d_dipoles_sans_fluo`
     - :doc:`da/05_da_1d_dipoles_avec_fluo`
   * - Dipôles, 2D
     - :doc:`da/06_da_2d_dipoles_sans_fluo`
     - :doc:`da/07_da_2d_dipoles_avec_fluo`
   * - Kienle (fréquences spatiales), 2D
     - :doc:`da/08_da_2d_kienle_sans_fluo`
     - :doc:`da/09_da_2d_kienle_avec_fluo`
   * - :doc:`III. Résolution exacte : DOM <dom/index>`
     - :doc:`dom/10_dom_1d_sans_fluo`
     - :doc:`dom/11_dom_1d_avec_fluo`

Parcours de lecture
-------------------

- **Parcours sans fluorescence** : chapitres 1, 3, 4, 6, 8 et 10.
- **Parcours complet** : les chapitres dans l'ordre. Chaque chapitre « avec
  fluorescence » suppose connu le chapitre « sans fluorescence » qui le précède,
  ainsi que le chapitre 2.
