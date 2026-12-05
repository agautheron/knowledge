Deux modèles, un repère
=======================

Avant de comparer deux nombres, il faut s'assurer qu'ils décrivent **la
même expérience** : même milieu, même source, même point d'observation,
mêmes unités. Ce chapitre fixe ces conventions une fois pour toutes.

Ce que calcule chaque code
--------------------------

.. figure:: figures/mr_modeles.png
   :width: 100%
   :align: center

   À gauche, MCX lance des photons depuis un faisceau pinceau à la surface
   et les suit jusqu'à leur sortie ou leur absorption. À droite, Redbird
   remplace le faisceau par une source ponctuelle isotrope placée à
   :math:`z_0 = \ell_{tr}` sous la surface et impose une condition de
   Robin, équivalente à une source image au-delà d'une frontière
   extrapolée :math:`-z_b`.

**MCX** résout l'équation du transfert radiatif (ETR) de manière
statistique. Ses entrées sont :math:`\mu_a`, :math:`\mu_s`, :math:`g` et
:math:`n` dans chaque voxel ; ses sorties sont une fluence (ou un taux de
fluence) par voxel et par porte temporelle, et, si on le demande, la liste
des photons détectés avec leurs chemins partiels.

**Redbird** résout l'approximation de la diffusion [Arridge1999]_ :

.. math::

   -\nabla\cdot\big(D\,\nabla\phi\big) + \Big(\mu_a + \frac{i\omega}{v}\Big)\phi
   = S, \qquad D = \frac{1}{3(\mu_a + \mu_s')}, \qquad v = \frac{c_0}{n},

avec la condition de bord de Robin [Haskell1994]_ :

.. math::

   \phi + 2AD\,\frac{\partial\phi}{\partial\hat{\mathbf n}} = 0, \qquad
   A = \frac{1 + R_{\text{eff}}}{1 - R_{\text{eff}}}.

Ses entrées sont :math:`\mu_a`, :math:`\mu_s'` et :math:`n` par
élément (ou par nœud) ; sa sortie est la fluence :math:`\phi` à chaque
nœud du maillage, et sa valeur aux détecteurs.

Les deux résultats ne peuvent coïncider que **là où la diffusion est
valable** : loin de la source (plus de quelques :math:`\ell_{tr} =
1/(\mu_a + \mu_s')`), pour :math:`\mu_a \ll \mu_s'`, et en dehors des
zones peu diffusantes. Le Monte Carlo est la référence ; la diffusion est
une approximation.

Unités
------

Les deux codes travaillent en **millimètres** :

.. list-table::
   :header-rows: 1
   :widths: 30 35 35

   * - Grandeur
     - MCX
     - Redbird
   * - Longueurs
     - voxels × ``unitinmm``
     - mm (coordonnées des nœuds)
   * - :math:`\mu_a`, :math:`\mu_s`, :math:`\mu_s'`
     - mm\ :sup:`-1`
     - mm\ :sup:`-1`
   * - Temps
     - s (``tstart``, ``tend``, ``tstep``)
     - s (``tstart``, ``tstep``, ``tend``), rad/s (``omega``)
   * - Fluence CW, source unité
     - mm\ :sup:`-2` (après intégration sur les portes)
     - mm\ :sup:`-2`
   * - Réflectance
     - mm\ :sup:`-2` (``cwdref``)
     - à calculer : :math:`\phi/(2A)` (chapitre 4)

.. tip::

   Gardez ``unitinmm = 1`` (voxels de 1 mm) pendant la mise au point. Avec
   un autre pas, les positions de MCX (``srcpos``, ``detpos``) restent en
   **unités de voxel** alors que le maillage de Redbird est en mm :
   multipliez les coordonnées des nœuds par ``unitinmm``.

Propriétés optiques
-------------------

Les deux codes rangent les propriétés dans un tableau ``prop`` de même
forme : **une ligne par milieu**, la ligne 0 (première ligne) décrivant
l'extérieur, colonnes ``[mua mus g n]``. Mais la deuxième colonne n'a pas
le même sens :

.. list-table::
   :header-rows: 1
   :widths: 20 40 40

   * - Colonne
     - MCX
     - Redbird
   * - 1
     - :math:`\mu_a`
     - :math:`\mu_a`
   * - 2
     - :math:`\mu_s` (coefficient de diffusion)
     - :math:`\mu_s'` (coefficient réduit)
   * - 3
     - :math:`g` (anisotropie)
     - ignoré (souvent 0)
   * - 4
     - :math:`n`
     - :math:`n`

On écrit donc une seule fois les propriétés :

.. code-block:: python

   mua, musp, g, n = 0.01, 1.0, 0.9, 1.37
   prop_rb  = [[0, 0, 1, 1], [mua, musp, 0, n]]
   prop_mcx = [[0, 0, 1, 1], [mua, musp / (1 - g), g, n]]

.. warning::

   Passer :math:`\mu_s'` à MCX avec :math:`g = 0.9` revient à diviser la
   diffusion par 10 : l'erreur la plus fréquente, et la plus spectaculaire.
   Inversement, ``g = 0`` avec :math:`\mu_s = \mu_s'` est parfaitement
   légitime pour MCX (diffusion isotrope) : loin de la source, le résultat
   est le même et la simulation est plus rapide.

L'indice :math:`n` intervient **deux fois** : dans la vitesse
:math:`v = c_0/n` (temps de vol, phase) et dans la réflexion au bord
(:math:`R_{\text{eff}}`). Un indice différent entre les deux codes donne à
la fois un décalage temporel et une erreur d'amplitude.

Voxels et nœuds
---------------

C'est la source d'écart la plus sournoise : un décalage d'un demi-voxel
sur la position de la source change la fluence de quelques pour cent près
de la surface, et beaucoup plus près de la source.

.. figure:: figures/mr_grille.png
   :width: 100%
   :align: center

   À gauche, avec ``cfg.issrcfrom0 = 1``, le voxel d'indice :math:`i`
   (compté à partir de 0) occupe :math:`[i, i+1]` : les coins des voxels
   (points bleus) sont aux coordonnées entières, les centres (croix) aux
   demi-entiers. Avec la convention par défaut (indices à partir de 1, en
   gris), tout est décalé d'une unité. À droite, chaque voxel est découpé
   en six tétraèdres le long de sa diagonale.

Dans MCX, ``cfg.issrcfrom0`` fixe l'origine du repère :

- ``issrcfrom0 = 1`` : le premier voxel occupe :math:`[0, 1]^3`. Une
  source en ``srcpos = [25, 25, 0]`` est sur la face supérieure, au coin
  commun de quatre voxels.
- ``issrcfrom0 = 0`` (défaut de ``mcxlab``) : le premier voxel occupe
  :math:`[1, 2]^3` et la même source se trouve **un voxel plus loin**
  dans chaque direction, c'est-à-dire **à l'intérieur** du milieu en
  :math:`z`.

La solution la plus sûre : **construire le maillage de Redbird sur la
grille de voxels**. Chaque coin de voxel devient un nœud, chaque voxel
devient six tétraèdres (découpage de Freudenthal ou de Kuhn [Freudenthal1942]_). Avec ``issrcfrom0 = 1``, un point de coordonnées
:math:`(x, y, z)` désigne le même endroit dans les deux codes. C'est ce que
fait ``grille_tetra`` :

.. tab:: Python

   .. literalinclude:: scripts/grille_tetra.py
      :language: python

.. tab:: MATLAB

   .. literalinclude:: scripts/grille_tetra.m
      :language: matlab

Pour comparer des volumes, on ramène la solution de Redbird aux voxels de
MCX :

.. math::

   \phi_{\text{vox}}(i,j,k) \approx \frac18 \sum_{c=1}^{8} \phi_c,

où les :math:`\phi_c` sont les valeurs aux huit coins du voxel. C'est la
valeur au centre du voxel (exacte pour une fonction
trilinéaire). Inversement, ne comparez pas le voxel de surface de MCX
(centré à :math:`z = 0.5` mm) au nœud de surface de Redbird (à
:math:`z = 0`) : près de la source, la fluence varie d'un facteur 2 sur
un millimètre.

.. note::

   Un maillage plus fin que la grille (``iso2mesh`` [FangISBI2009]_, ``s2m``) est possible,
   mais il faut alors **interpoler** la solution de Redbird aux centres des
   voxels (``meshinterp`` ou ``tsearchn``) plutôt que moyenner des nœuds.
   La grille tétraédrique a aussi l'avantage de donner exactement les
   mêmes frontières de régions que le volume étiqueté de MCX.

Conditions aux limites
----------------------

.. list-table::
   :header-rows: 1
   :widths: 30 35 35

   * - Situation
     - MCX
     - Redbird
   * - Milieu d'indice :math:`n`, extérieur d'indice 1
     - ``isreflect = 1`` (Fresnel à chaque sortie)
     - :math:`R_{\text{eff}}(n)` calculé à partir de ``prop``
   * - Bord parfaitement absorbant
     - ``isreflect = 0`` ou :math:`n = 1`
     - :math:`n = 1` (:math:`R_{\text{eff}} = 0`, :math:`A = 1`)
   * - Faces différentes
     - ``cfg.bc`` (lettres par face)
     - non prévu sur un maillage général

Avec :math:`n = 1.37`, :math:`R_{\text{eff}} \approx 0.47` et
:math:`A \approx 2.8` : oublier ``isreflect`` dans MCX revient à
simuler un autre milieu : la réflectance et la fluence diffèrent de
plusieurs dizaines de pour cent.

.. tip::

   Pour un premier essai, mettez :math:`n = 1` **dans les deux codes** :
   plus de Fresnel ni de :math:`R_{\text{eff}}`. Une fois l'accord obtenu,
   repassez à l'indice réel.

Sources
-------

- **MCX** lance par défaut un **faisceau pinceau** (``srctype = 'pencil'``)
  à ``srcpos`` dans la direction ``srcdir``. Le premier événement de
  diffusion a lieu en moyenne à :math:`1/\mu_t` sous la surface.
- **Redbird** place une **source ponctuelle isotrope** que ``meshprep``
  enfonce de :math:`\ell_{tr} = 1/(\mu_a + \mu_s')` le long de ``srcdir``
  (et fait de même pour les détecteurs, le long de ``detdir``). C'est le
  modèle classique du faisceau collimaté en diffusion [Farrell1992]_.

Les deux sources sont équivalentes **loin de la source** seulement ; près
d'elle, la diffusion surestime ou sous-estime la fluence selon la
profondeur (chapitre 2).

.. warning::

   Donnez à Redbird la position **de surface** (comme à MCX) et laissez
   ``meshprep`` l'enfoncer. Si vous placez vous-même la source à
   :math:`\ell_{tr}`, elle sera enfoncée deux fois.

Normalisation
-------------

Avec ``isnormalized = 1`` (défaut), MCX [MCXdoc]_ normalise la fluence par
l'énergie lancée : pour ``outputtype = 'flux'``, on obtient un taux de
fluence en mm\ :sup:`-2` s\ :sup:`-1` par porte, pour une source
d'énergie unité. La **fluence CW** est la somme sur les portes multipliée
par la durée d'une porte :

.. math::

   \phi_{\text{CW}}(\mathbf r) = \sum_k \text{flux}_k(\mathbf r)\,\Delta t.

Redbird résout pour une source de puissance unité : :math:`\phi` est
directement en mm\ :sup:`-2`. Les deux nombres se comparent alors sans
autre facteur.

Exercices
---------

Exercice 1.1 · Propriétés mal recopiées
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Un utilisateur passe ``prop = [[0,0,1,1],[0.01, 1, 0.9, 1.37]]`` aux
deux codes. Que simule MCX ? Quel est le rapport des
:math:`\ell_{tr}` vus par les deux codes ?

.. solution::

   MCX voit :math:`\mu_s = 1` mm\ :sup:`-1` et :math:`g = 0.9`, donc
   :math:`\mu_s' = 0.1` mm\ :sup:`-1` ; Redbird voit :math:`\mu_s' = 1`
   mm\ :sup:`-1`. :math:`\ell_{tr}` vaut 9.1 mm pour MCX et 0.99 mm pour
   Redbird : un rapport de 9. Le milieu de MCX est presque transparent à
   l'échelle des distances source-détecteur usuelles, la comparaison
   n'a aucun sens.

Exercice 1.2 · Voxels de 0.5 mm
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Un volume MCX de 60 × 60 × 30 voxels de 0.5 mm (``unitinmm = 0.5``),
``issrcfrom0 = 1``, source en ``srcpos = [60, 60, 0]``. Où placer la
source dans un maillage Redbird construit avec ``grille_tetra(60, 60,
30, h=0.5)`` ?

.. solution::

   La source MCX est en voxels : :math:`(60, 60, 0) \times 0.5 = (30,
   30, 0)` mm, sur la face supérieure. Le maillage a ses nœuds en mm
   (pas de 0.5) : on donne ``srcpos = [30, 30, 0]`` à Redbird.

Exercice 1.3 · Moyenne des coins
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pourquoi la moyenne des huit coins est-elle une bonne estimation de la
fluence au centre d'un voxel loin de la source, mais pas dans le voxel
qui contient la source ?

.. solution::

   La moyenne des coins est exacte pour une fonction trilinéaire et
   d'ordre :math:`h^2` pour une fonction régulière. Près de la source,
   :math:`\phi \propto 1/r` n'est ni régulière ni bien représentée par
   des éléments linéaires : ni la valeur aux nœuds ni la moyenne ne
   représentent la fluence moyenne du voxel. De toute façon, la
   diffusion n'est pas valable à cet endroit.
