Reconstruction 3D par stéréovision
==================================

.. admonition:: Objectifs
   :class: objectives

   - Comprendre pourquoi deux vues permettent de reconstruire la 3D.
   - Détecter, décrire et apparier des points d'intérêt.
   - Estimer un modèle de façon robuste avec RANSAC.
   - Exprimer la géométrie épipolaire et l'exploiter pour la reconstruction.

Diapositives du cours : `diapositives <../slides/reco3d/index.html>`__.

Introduction
------------

Restaurer la structure 3D d'une scène à partir d'une **seule vue** est
difficile : tous les points d'un même rayon optique se projettent sur le
même pixel. Avec **deux vues**, un point :math:`P` de la scène est à
l'intersection des deux rayons optiques :math:`\ell` et :math:`\ell'` issus
de ses images :

.. math::

   P = \ell \times \ell'.

C'est la **triangulation**. Elle suppose de connaître les caméras et,
surtout, de savoir **quels points des deux images se correspondent**.

Correspondance et points d'intérêt
----------------------------------

Les représentations globales de l'image sont peu robustes aux occultations,
aux changements de point de vue et à l'encombrement de la scène. On décrit
et on apparie plutôt des **régions locales** :

1. trouver un ensemble de **points d'intérêt** distinctifs ;
2. définir une région autour de chaque point ;
3. extraire et normaliser le contenu de cette région ;
4. calculer un **descripteur** local à partir de la région normalisée ;
5. **apparier** les descripteurs.

Deux problèmes se posent : détecter les mêmes points **indépendamment**
dans chaque image, ce qui exige un détecteur **répétable** ; puis
reconnaître pour chaque point celui qui lui correspond, ce qui exige un
descripteur **fiable et distinctif**.

Détection
~~~~~~~~~

.. admonition:: Qualités d'un bon point d'intérêt

   - **Répétabilité** : il est retrouvé malgré les transformations
     géométriques (rotation, échelle) et photométriques (intensité).
   - **Saillance** : chaque point est distinct.
   - **Compacité** : beaucoup moins de points que de pixels.
   - **Localité** : il occupe une petite partie de l'image, ce qui le rend
     robuste à l'encombrement et à l'occultation.

On veut des emplacements **invariants** aux transformations photométriques
et **équivariants** aux transformations géométriques : si l'image est
transformée, les points détectés se déplacent avec elle.

.. list-table:: Grandes familles de détecteurs
   :header-rows: 1

   * - Détecteurs d'angles
     - Détecteurs de blobs
   * - Hessien et Harris
     - laplacien, différence de gaussiennes (DoG)
   * - Harris-Laplace, Hessian-Laplace
     - Harris-affine, Hessian-affine
   * - EBR, IBR
     - MSER (régions extrêmes maximalement stables)

**Détecteur de Harris.** Un coin se reconnaît facilement à travers une
petite fenêtre : déplacer la fenêtre dans **n'importe quelle** direction
change fortement l'intensité. Dans une région plate, aucune direction ne
change l'intensité ; le long d'un bord, la direction du bord ne la change
pas. Pour un déplacement :math:`(u, v)` d'une fenêtre :math:`w`, la
variation d'intensité s'approche au second ordre par

.. math::

   E(u, v) = \sum_{x, y} w(x, y)\,\big[I(x + u, y + v) - I(x, y)\big]^2
   \approx \begin{pmatrix} u & v \end{pmatrix} M
   \begin{pmatrix} u \\ v \end{pmatrix},
   \qquad
   M = \sum_{x, y} w(x, y)
   \begin{pmatrix} I_x^2 & I_x I_y \\ I_x I_y & I_y^2 \end{pmatrix}.

Les valeurs propres :math:`\lambda_1, \lambda_2` de :math:`M` classent le
point : toutes deux faibles pour une région plate, une seule grande pour un
bord, toutes deux grandes pour un coin. Harris évite le calcul des valeurs
propres avec la réponse
:math:`R = \det M - k\,(\operatorname{tr} M)^2`, avec :math:`k` de l'ordre
de 0,04 à 0,06.

.. admonition:: Exercice 1.1

   Exprimer :math:`R` en fonction de :math:`\lambda_1` et
   :math:`\lambda_2`. Dans quelles régions du plan
   :math:`(\lambda_1, \lambda_2)` :math:`R` est-il grand et positif, grand
   et négatif, proche de zéro ? Le détecteur de Harris est-il invariant à
   la rotation ? au changement d'échelle ?

Description
~~~~~~~~~~~

Un descripteur doit être **invariant** (aux rotations, au changement
d'échelle, à l'exposition) et **discriminant** (unique pour chaque point).
La liste brute des intensités d'un patch autour du point est le descripteur
le plus simple, mais elle est très sensible aux moindres décalages et
rotations.

Le descripteur **SIFT** (*Scale Invariant Feature Transform*, Lowe 2004)
regroupe les pixels du voisinage en sous-zones et construit pour chacune un
**histogramme des orientations du gradient**, après normalisation de
l'échelle et de l'orientation dominante. Il est extrêmement robuste : il
supporte des rotations hors plan d'environ 60° et de forts changements
d'éclairage, et peut fonctionner en temps réel. De nombreuses variantes
existent : SURF, HOG, GLOH, PCA-SIFT, BRIEF, ORB…

Appariement
~~~~~~~~~~~

Pour trouver la meilleure correspondance dans :math:`I_2` d'un descripteur
de :math:`I_1`, on définit une **distance** entre descripteurs, puis on
cherche le descripteur de distance minimale.

.. list-table::
   :header-rows: 1

   * - Mesure
     - Formule
   * - norme :math:`L_1` (SAD)
     - :math:`d(f_a, f_b) = \sum |f_a - f_b|`
   * - norme :math:`L_2` (SSD)
     - :math:`d(f_a, f_b) = \sum (f_a - f_b)^2`
   * - distance de Hamming (descripteurs binaires)
     - :math:`d(f_a, f_b) = \sum \operatorname{XOR}(f_a, f_b)`

La distance :math:`\|f_1 - f_2\|` seule peut être faible pour des
appariements ambigus. On lui préfère le **test de ratio**
:math:`\|f_1 - f_2\| / \|f_1 - f_2'\|`, où :math:`f_2` et :math:`f_2'` sont
la meilleure et la deuxième meilleure correspondance : ce ratio est élevé
pour les appariements ambigus.

Le **seuil** sur la distance règle le compromis entre vrais positifs
(appariements corrects détectés) et faux positifs (appariements incorrects
acceptés) ; on l'évalue par une courbe ROC. Pour éliminer les appariements
aberrants (*outliers*), on utilise :

- le **test de recoupement** (*cross-check*) : on ne garde
  :math:`(f_a, f_b)` que si :math:`f_b` est le meilleur appariement de
  :math:`f_a` dans :math:`I_b` et réciproquement ;
- l'estimation robuste d'un modèle géométrique par **RANSAC**.

RANSAC
~~~~~~

Un ajustement par moindres carrés est faussé par les points aberrants. Il
n'est pas non plus possible de tester tous les sous-ensembles de points. On
**émet des hypothèses et on les teste** : pour une droite candidate, on
compte les points qui « concordent » avec elle (à faible distance), ses
*inliers*, et l'on garde la droite qui en a le plus.

.. admonition:: Algorithme RANSAC (*RANdom SAmple Consensus*, Fischler et Bolles 1981)

   Répéter :math:`N` fois :

   1. tirer au hasard un échantillon minimal de :math:`n` points ;
   2. calculer les paramètres du modèle à partir de cet échantillon ;
   3. trouver les *inliers* de ce modèle ;
   4. si leur nombre est suffisant, réestimer le modèle par moindres carrés
      sur tous les *inliers* ;
   5. conserver le modèle qui a le plus d'*inliers*.

.. figure:: ../figures/r3d_ransac.png
   :width: 85%

   Ajustement d'une droite en présence de points aberrants : moindres
   carrés (à gauche) et RANSAC, avec la bande de tolérance et les
   *inliers* retenus (à droite).

**Nombre d'itérations.** Soit :math:`e` la proportion de points aberrants
et :math:`n` la taille de l'échantillon minimal (2 pour une droite). Un
échantillon est entièrement correct avec la probabilité
:math:`(1 - e)^n`. Pour obtenir au moins un échantillon correct avec la
probabilité :math:`p`, il faut

.. math::

   N \ge \frac{\log(1 - p)}{\log\big(1 - (1 - e)^n\big)}.

.. list-table:: Nombre d'itérations :math:`N` pour :math:`p = 0{,}99`
   :header-rows: 1
   :stub-columns: 1

   * - :math:`n` \\ :math:`e`
     - 5 %
     - 10 %
     - 20 %
     - 30 %
     - 40 %
     - 50 %
   * - 2
     - 2
     - 3
     - 5
     - 7
     - 11
     - 17
   * - 4
     - 3
     - 5
     - 9
     - 17
     - 34
     - 72
   * - 8
     - 5
     - 9
     - 26
     - 78
     - 272
     - 1177

Pour l'alignement d'images, chaque échantillon est un ensemble de
correspondances, et :math:`n` dépend du modèle de mouvement.

RANSAC est simple, général et fonctionne souvent bien en pratique. Il a
cependant des paramètres à régler, nécessite parfois beaucoup
d'itérations et peut échouer pour des taux d'*inliers* très faibles. Une
stratégie de vote comme la transformée de Hough tolère un fort taux de
points aberrants.

.. admonition:: Exercice 1.2

   Retrouver la formule donnant :math:`N`. Combien d'itérations faut-il
   pour estimer une matrice fondamentale (8 correspondances) avec 25 %
   d'appariements aberrants et :math:`p = 0{,}99` ?

Géométrie épipolaire
--------------------

Deux caméras de centres :math:`C_g` et :math:`C_d` observent un point
:math:`X`. On définit :

- la **ligne de base**, qui joint les deux centres optiques ;
- le **plan épipolaire**, qui contient :math:`X`, :math:`C_g` et
  :math:`C_d` ;
- les **épipôles** :math:`e_g` et :math:`e_d`, intersections de la ligne de
  base avec les plans image ;
- les **lignes épipolaires** :math:`\ell_g` et :math:`\ell_d`,
  intersections du plan épipolaire avec les plans image.

.. admonition:: Contrainte épipolaire

   Le correspondant d'un point :math:`x_g` de l'image gauche se trouve
   nécessairement sur la ligne épipolaire :math:`\ell_d` associée, et
   réciproquement. La recherche des correspondances passe ainsi d'une
   recherche 2D à une recherche **1D**.

Lorsque les plans image sont parallèles à la ligne de base, les épipôles
sont rejetés à l'infini et les lignes épipolaires sont **parallèles** à
l'axe horizontal des images.

**Produit vectoriel matriciel.** Pour :math:`a = (a_1, a_2, a_3)^t`, on note
:math:`[a]_\times` la matrice antisymétrique telle que
:math:`a \times b = [a]_\times\,b` :

.. math::

   [a]_\times = \begin{pmatrix}
     0 & -a_3 & a_2 \\
     a_3 & 0 & -a_1 \\
     -a_2 & a_1 & 0
   \end{pmatrix}.

Pour toute matrice :math:`M` inversible,
:math:`[Ma]_\times = \det(M)\,M^{-t}[a]_\times M^{-1}`, et
:math:`[a]_\times[a]_\times = aa^t - \|a\|^2 I`.

**Matrice essentielle.** Soit :math:`(R, T)` le déplacement de la caméra
gauche vers la caméra droite. En coordonnées normalisées
(:math:`\hat{x} = K^{-1}x`), les vecteurs :math:`\hat{x}_d`,
:math:`R\hat{x}_g` et :math:`T` sont coplanaires (ils sont dans le plan
épipolaire), d'où

.. math::

   \hat{x}_d^{\,t}\,E\,\hat{x}_g = 0,
   \qquad E = [T]_\times R.

**Matrice fondamentale.** En coordonnées pixels, avec les matrices
intrinsèques :math:`K_g` et :math:`K_d` :

.. math::

   x_d^{\,t}\,F\,x_g = 0,
   \qquad F = K_d^{-t}\,E\,K_g^{-1}.

.. admonition:: Propriétés de la matrice fondamentale

   - :math:`F` ne dépend que des matrices de projection
     (:math:`K_g`, :math:`K_d`, :math:`R`, :math:`T`).
   - :math:`F` est de rang 2 et possède 7 degrés de liberté.
   - :math:`F^t` est la matrice fondamentale du couple
     (:math:`C_d`, :math:`C_g`).
   - Lignes épipolaires : :math:`\ell_d = F\,x_g` et
     :math:`\ell_g = F^t\,x_d`.
   - Épipôles : :math:`F\,e_g = 0` et :math:`F^t\,e_d = 0`.

:math:`F` s'estime à partir de correspondances seules (algorithme des
8 points), de façon robuste avec RANSAC.

.. admonition:: Exercice 1.3

   Montrer que :math:`E = [T]_\times R` à partir de la coplanarité de
   :math:`\hat{x}_d`, :math:`R\hat{x}_g` et :math:`T`. Pourquoi :math:`F`
   est-elle de rang 2 ? Pourquoi a-t-elle 7 degrés de liberté et non 8 ?

Rectification et « miracle stéréo »
-----------------------------------

La **rectification** transforme les images pour se ramener à la
configuration où les lignes épipolaires sont horizontales et alignées. Il
s'agit de deux rotations des caméras autour de leur centre optique, donc de
deux **homographies** appliquées aux images.

Avec deux images quelconques non calibrées dans lesquelles on a trouvé des
points homologues, on peut ainsi :

1. identifier la géométrie épipolaire, ce qui fournit une contrainte
   d'appariement pour l'estimation robuste ;
2. rectifier les images, pour chercher les correspondances sur une même
   ligne ;
3. estimer la **disparité** associée à chaque point de la scène ;
4. estimer les matrices de projection et reconstruire la scène, à une
   transformation près.

.. figure:: ../figures/r3d_stereo_rectifiee.png
   :width: 55%

   Configuration stéréoscopique rectifiée : deux caméras de focale
   :math:`f` séparées par la base :math:`B` observent le point :math:`P`
   à la profondeur :math:`Z`.

.. admonition:: Exercice 1.4 · Configuration rectifiée

   On considère une configuration stéréoscopique rectifiée et, pour
   simplifier, des caméras réduites à une ligne.

   1. Donner :math:`Z` en fonction de :math:`B`, :math:`f` et des
      coordonnées image :math:`x` et :math:`x'`.
   2. La scène est globalement à une distance :math:`H` des caméras et
      l'appariement des points conduit à une erreur :math:`\mathrm{d}x`.
      Quel facteur gouverne l'erreur en :math:`Z` au premier ordre ?
   3. Comment l'incertitude sur :math:`Z` évolue-t-elle quand :math:`Z`
      augmente ?

TP · Odométrie par stéréovision
-------------------------------

Un robot embarque un système stéréo calibré et rectifié. À chaque instant :

1. il reconstruit en 3D des points extraits de l'environnement ;
2. il suit ces points dans l'image à l'instant suivant ;
3. il calcule sa pose par rapport au modèle 3D construit à l'étape 1.

.. admonition:: À retenir

   - La reconstruction 3D repose sur la mise en correspondance : détecteur
     répétable (Harris, DoG) et descripteur invariant et discriminant
     (SIFT et variantes).
   - Le test de ratio et RANSAC éliminent les appariements aberrants.
   - La contrainte épipolaire :math:`x_d^{\,t}\,F\,x_g = 0` réduit la
     recherche des correspondances à une ligne ; la rectification rend ces
     lignes horizontales.
   - En configuration rectifiée, la profondeur se déduit de la disparité.
