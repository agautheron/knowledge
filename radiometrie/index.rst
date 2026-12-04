Radiométrie
===========

.. toctree::
   :hidden:
   :maxdepth: 2

   notations
   01_geometrie
   02_grandeurs
   03_transferts
   04_sources
   05_surfaces
   06_photometrie
   07_detection

*Notes de cours, niveau M2.*

La **radiométrie** est la science de la mesure du rayonnement
électromagnétique : combien de puissance une source émet, dans quelles
directions, et combien en reçoit un détecteur placé à une certaine distance,
derrière un instrument d'optique. Elle est indispensable dès qu'il faut
**dimensionner** un système optique : choisir une source, prévoir le signal
d'une caméra, estimer un rapport signal sur bruit, étalonner un capteur ou
comparer deux instruments.

Ces notes construisent les outils pas à pas, en s'appuyant sur de nombreux
**schémas**. Le fil conducteur est simple : toutes les grandeurs
radiométriques dérivent d'une seule, la **luminance**, et d'un seul facteur
géométrique, l'**étendue**. Une fois ces deux notions comprises, la plupart
des bilans de puissance se ramènent à un produit.

Objectifs
---------

À l'issue du cours, vous saurez :

- manipuler les angles solides et calculer l'étendue géométrique d'un
  faisceau ou d'un instrument ;
- définir sans ambiguïté le flux, l'exitance, l'éclairement, l'intensité et
  la luminance, ainsi que leurs versions spectrales et photoniques ;
- utiliser la conservation de la luminance pour calculer l'éclairement
  produit par une source, ou dans le plan image d'une caméra ;
- décrire l'émission thermique (loi de Planck, émissivité) et les sources
  lambertiennes ;
- décrire la réflexion par une surface à l'aide de la BRDF, et exploiter une
  sphère intégrante ;
- passer des grandeurs radiométriques aux grandeurs photométriques (lumen,
  candela, lux) ;
- établir le bilan complet d'une chaîne de mesure, du photon au compte
  numérique, avec son rapport signal sur bruit et son étalonnage.

Plan du cours
-------------

Les symboles et unités sont rassemblés dans la page :doc:`notations`.

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Chapitre
     - Contenu
   * - :doc:`01_geometrie`
     - Angle plan et angle solide, coordonnées sphériques, angle solide
       projeté, étendue géométrique, invariant de Lagrange.
   * - :doc:`02_grandeurs`
     - Flux, exitance, éclairement, intensité, luminance ; grandeurs
       spectrales et photoniques ; tableau de synthèse.
   * - :doc:`03_transferts`
     - Conservation de la luminance, loi en inverse du carré et en
       :math:`\cos^3\theta`, source étendue, facteur de forme, équation de
       la caméra.
   * - :doc:`04_sources`
     - Sources lambertiennes, corps noir (Planck, Wien, Stefan-Boltzmann),
       émissivité et loi de Kirchhoff, Soleil.
   * - :doc:`05_surfaces`
     - Réflectance, transmittance, absorptance ; BRDF ; surfaces
       lambertiennes et spéculaires ; Fresnel ; sphère intégrante.
   * - :doc:`06_photometrie`
     - Sensibilité de l'œil :math:`V(\lambda)`, lumen, candela, lux,
       efficacité lumineuse.
   * - :doc:`07_detection`
     - Réponse des détecteurs, bruits, NEP, rapport signal sur bruit,
       bilan d'une chaîne de mesure, étalonnage.

Chaque chapitre se termine par des **exercices corrigés** : essayez de les
résoudre avant de déplier la solution.

Prérequis
---------

- Optique géométrique : lentilles minces, pupilles, nombre d'ouverture
  (voir par exemple le :doc:`chapitre II <../dm_optique/cm/02_optique_geometrique>`
  du cours DM Optique).
- Intégrales doubles en coordonnées sphériques.
- Notions de base sur les ondes électromagnétiques et le photon.
