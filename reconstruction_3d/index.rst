Reconstruction 3D
=================

.. toctree::
   :hidden:
   :caption: Cours magistraux (CM)

   cm/01_reconstruction_3d

Cours de la majeure *IMI* d'ETI à CPE Lyon, en S9, dans le module
*Acquisition, calibrage et reconstruction 3D*.

.. note::

   Ce cours réutilise des supports de Fei-Fei Li, Silvio Savarese, Kristen
   Grauman, Noah Snavely, Pascal Monasse et Guy Le Besnerais.

Présentation
------------

Une seule image ne suffit pas à retrouver la structure 3D d'une scène : la
projection de la 3D vers le plan image est intrinsèquement ambiguë. Avec
deux vues, on peut **trianguler** chaque point, à condition de savoir quels
pixels des deux images correspondent au même point de la scène. Le cours
traite donc d'abord la **mise en correspondance** (points d'intérêt,
descripteurs, appariement robuste), puis la **géométrie épipolaire** et
l'estimation de la profondeur en stéréovision.

Objectifs
---------

À l'issue du cours, vous saurez :

- détecter et décrire des points d'intérêt (Harris, SIFT) ;
- apparier des descripteurs et rejeter les appariements aberrants
  (test de ratio, RANSAC) ;
- exprimer la contrainte épipolaire avec les matrices essentielle et
  fondamentale ;
- relier disparité et profondeur dans une configuration rectifiée.

Organisation
------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Séance
     - Contenu
   * - :doc:`cm/01_reconstruction_3d`
     - Points d'intérêt, appariement, RANSAC, géométrie épipolaire,
       rectification, profondeur.
   * - TP
     - Odométrie par stéréovision.

Références
----------

- R. I. Hartley, A. Zisserman, *Multiple View Geometry in Computer Vision*,
  2\ :sup:`e` éd., Cambridge University Press, 2004.
- R. Szeliski, *Computer Vision: Algorithms and Applications*,
  2\ :sup:`e` éd., Springer, 2022 (https://szeliski.org/Book/).
- D. G. Lowe, « Distinctive image features from scale-invariant
  keypoints », *IJCV* 60(2), 91–110, 2004.
- M. A. Fischler, R. C. Bolles, « Random sample consensus », *Commun.
  ACM* 24(6), 381–395, 1981.
- C. Harris, M. Stephens, « A combined corner and edge detector », *Alvey
  Vision Conference*, 147–151, 1988.
