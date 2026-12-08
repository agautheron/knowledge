Contours et transformée de Hough
================================

.. admonition:: Objectifs
   :class: objectives

   - Détecter des contours avec des filtres passe-haut et améliorer le
     résultat par pré- et post-traitements.
   - Comprendre les quatre étapes du détecteur de Canny.
   - Détecter des droites et des cercles avec la transformée de Hough.

Diapositives du cours : `diapositives <../slides/detection-contours/index.html>`__.

Détection de contours
---------------------

Une image est **structurée** : un dessin réduit à ses seuls contours reste
parfaitement lisible. Un contour correspond à une **variation brutale de
l'intensité**, donc à des hautes fréquences : on le détecte par **filtrage
passe-haut**.

.. list-table:: Filtres passe-haut pour la détection de contours
   :header-rows: 1
   :widths: 25 75

   * - Filtre
     - Principe
   * - filtres fréquentiels
     - atténuation des basses fréquences dans le domaine de Fourier
   * - dérivateurs d'ordre 1
     - gradients :math:`I_x` et :math:`I_y` (Prewitt, Sobel…), puis norme
       :math:`G = \sqrt{I_x^2 + I_y^2}`
   * - laplacien
     - dérivée seconde :math:`\Delta I = I_{xx} + I_{yy}` ; les contours
       sont aux passages par zéro

Ces filtres linéaires sont simples à mettre en œuvre, **mais peu robustes au
bruit** : le bruit est lui aussi composé de hautes fréquences, que les
filtres amplifient.

Deux familles d'améliorations sont possibles :

- **pré-traitements** (passe-bas, filtre médian, lissage morphologique) :
  ils éliminent tout ou partie du bruit, mais suppriment certains contours,
  impossibles à reconstruire ensuite, et peuvent en ajouter d'autres ;
- **post-traitements** sur la norme du gradient (seuillage, suppression des
  non-maxima, hystérésis) : ils conservent les détails haute fréquence,
  mais n'éliminent que partiellement le bruit et peuvent supprimer
  certains contours.

Détecteur de contours de Canny
------------------------------

Le filtre de Canny (1986) combine pré- et post-traitements pour répondre à
trois critères :

- **bonne détection** des points de contour, même de faible intensité ;
- **localisation fiable** des points de contour ;
- **unicité** de la détection : un seul point par contour.

.. admonition:: Algorithme de Canny

   1. **Réduction du bruit** par un filtre passe-bas, en général gaussien.
   2. **Calcul de la norme du gradient** : gradients :math:`I_x` et
      :math:`I_y` par filtrage dérivateur, puis
      :math:`G = \sqrt{I_x^2 + I_y^2}`.
   3. **Suppression des non-maxima** (*Non-Maximal Suppression*, NMS) : on
      calcule la direction du gradient
      :math:`\theta = \operatorname{atan}(I_y / I_x)` et l'on ne conserve
      :math:`G(i, j)` que s'il est un maximum local dans cette direction,
      c'est-à-dire si :math:`G(i, j) \ge G(i_1, j_1)` et
      :math:`G(i, j) \ge G(i_2, j_2)`, où :math:`(i_1, j_1)` et
      :math:`(i_2, j_2)` sont les voisins de part et d'autre du pixel le
      long du gradient. Sinon, :math:`G(i, j) \leftarrow 0`.
   4. **Seuillage par hystérésis**, avec un seuil bas :math:`s_{low}` et
      un seuil haut :math:`s_{high}` :

      - si :math:`G > s_{high}`, le contour est retenu ;
      - si :math:`s_{low} < G < s_{high}`, il n'est retenu que s'il est
        connecté à un contour retenu ;
      - si :math:`G < s_{low}`, il est supprimé.

La NMS amincit les contours à un pixel d'épaisseur (critère d'unicité) ;
l'hystérésis élimine les réponses isolées dues au bruit tout en préservant
les contours faibles mais continus (critère de bonne détection).

.. figure:: ../figures/dc_canny.png
   :width: 100%

   Étapes du détecteur de Canny sur une image bruitée : image, norme du
   gradient après lissage, suppression des non-maxima, puis seuillage par
   hystérésis.

.. admonition:: Exercice 1.1

   Implémenter le détecteur de Canny en Python (ou en MATLAB) à l'aide de
   filtres de convolution. Étudier l'influence de l'écart type du filtre
   gaussien et des deux seuils de l'hystérésis sur le résultat.

Transformée de Hough
--------------------

La transformée de Hough est l'outil standard pour la **reconnaissance de
droites, de cercles, d'ellipses**, et plus généralement de toute courbe
paramétrée par peu de paramètres. Elle s'applique à une carte de contours
mais **ne permet pas, à elle seule, de définir un contour**.

Développée par P. Hough en 1962, elle a été généralisée sous sa forme
actuelle par R. Duda et P. Hart en 1972.

Détection de droites
~~~~~~~~~~~~~~~~~~~~

**Principe.** Pour chaque point de l'objet, on considère toutes les droites
qui passent par ce point. Les droites **les plus décrites** sont celles qui
sont présentes dans l'image.

On change de repère, de l'espace image :math:`\mathcal{I}(x, y)` vers
l'espace des paramètres :math:`\mathcal{H}(a, b)` :

.. list-table::
   :header-rows: 1

   * - Espace image :math:`\mathcal{I}(x, y)`
     - Espace des paramètres :math:`\mathcal{H}(a, b)`
   * - droite :math:`D_i : y = a_i x + b_i`
     - point :math:`(a_i, b_i)`
   * - toutes les droites passant par :math:`P_i = (x_i, y_i)`
     - droite :math:`D_i : b = -a\,x_i + y_i`

Des points alignés dans l'image donnent des droites qui se coupent en un
même point :math:`(\hat{a}, \hat{b})` de l'espace des paramètres : ce point
définit la droite :math:`y = \hat{a}x + \hat{b}` qui les relie. Cette
première approche ne permet cependant **pas de traiter les droites
verticales** (:math:`a = \infty`).

**Paramétrisation polaire.** On représente plutôt une droite par sa
distance signée à l'origine :math:`\rho` et par l'angle :math:`\theta` de
sa normale :

.. math::

   D : \begin{pmatrix} x \\ y \end{pmatrix} \cdot
   \begin{pmatrix} \cos\theta \\ \sin\theta \end{pmatrix} = \rho
   \quad\Longleftrightarrow\quad
   \rho = x\cos\theta + y\sin\theta.

Toutes les droites passant par :math:`P_i = (x_i, y_i)` forment alors, dans
l'espace :math:`\mathcal{H}(\theta, \rho)`, une **sinusoïde**
:math:`C_i : \rho = x_i\cos\theta + y_i\sin\theta`. L'intersection des
sinusoïdes de points alignés donne les paramètres
:math:`(\hat{\theta}, \hat{\rho})` de la droite.

.. figure:: ../figures/dc_hough_principe.png
   :width: 85%

   Trois points alignés dans l'espace image (à gauche) et leurs sinusoïdes
   dans l'espace des paramètres (à droite), qui se coupent en
   :math:`(\hat{\theta}, \hat{\rho})`.

**Matrice d'accumulation.** Pour trouver numériquement les points où se
coupent le plus grand nombre de courbes, on discrétise l'espace des
paramètres en une **matrice d'accumulation** :math:`H` dont on cherche les
maxima locaux.

.. admonition:: Algorithme de la transformée de Hough (droites)

   Données : une image de contours de taille :math:`N_1 \times N_2`,
   :math:`\rho \in [-\rho_{\max}, \rho_{\max}]` avec
   :math:`\rho_{\max} = \sqrt{(N_1 - 1)^2 + (N_2 - 1)^2}`, et
   :math:`\theta \in [0, \pi[`.

   1. Pour chaque point :math:`P` de l'objet, ajouter à :math:`H` la
      sinusoïde de :math:`P`.
   2. Déterminer les maxima locaux de :math:`H` (seuillage
      :math:`H(\theta, \rho) \ge` seuil, :math:`n` plus grandes valeurs,
      filtre max…).
   3. Pour chaque maximum local :math:`(\theta, \rho)`, tracer la droite
      correspondante dans l'espace image.

.. figure:: ../figures/dc_hough_exemple.png
   :width: 100%

   Carte de contours (à gauche), matrice d'accumulation et maxima locaux
   retenus (au centre), droites détectées (à droite).

Le choix du critère de sélection des maxima est déterminant : un seuil trop
bas fait apparaître des droites parasites, un seuil trop haut en manque.

Détection de cercles
~~~~~~~~~~~~~~~~~~~~

**Rayon** :math:`r` **connu.** En chaque point :math:`P_i = (x_i, y_i)`, on
considère tous les cercles de centre :math:`(a, b)` et de rayon :math:`r`
qui passent par :math:`P_i`. Dans l'espace des paramètres
:math:`\mathcal{H}(a, b)`, ces centres forment le cercle

.. math::

   (x_i - a)^2 + (y_i - b)^2 = r^2.

Les cercles associés aux points d'un même cercle de l'image se coupent en
son centre.

.. figure:: ../figures/dc_hough_cercles.png
   :width: 75%

   Trois points d'un cercle de rayon :math:`r` (à gauche) et les cercles de
   centres possibles dans l'espace :math:`\mathcal{H}(a, b)` (à droite),
   qui se coupent au centre recherché.

**Rayon inconnu.** Si :math:`r \in [r_{\min}, r_{\max}]`, l'espace des
paramètres devient tridimensionnel, :math:`\mathcal{H}(a, b, r)`, et chaque
point de l'image y décrit un **cône**. La matrice d'accumulation est alors
un tableau 3D, ce qui augmente fortement le coût en calcul et en mémoire.

.. admonition:: Exercice 1.2

   Implémenter la transformée de Hough pour les droites, puis pour les
   cercles de rayon connu. Appliquer la chaîne Canny + Hough à une photo
   (par exemple des lettres formées de pièces de bois) et discuter le choix
   de la discrétisation de :math:`(\theta, \rho)` et du critère de sélection
   des maxima.

.. admonition:: À retenir

   - Les filtres passe-haut détectent les contours mais amplifient le
     bruit.
   - Le détecteur de Canny enchaîne lissage, norme du gradient, suppression
     des non-maxima et seuillage par hystérésis.
   - La transformée de Hough transforme la détection d'une forme
     paramétrée en une recherche de maxima dans une matrice
     d'accumulation ; la paramétrisation polaire
     :math:`\rho = x\cos\theta + y\sin\theta` traite toutes les droites.
