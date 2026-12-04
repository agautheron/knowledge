1 · Géométrie du rayonnement
============================

.. admonition:: Objectifs
   :class: objectives

   - Définir l'angle solide et le calculer pour un cône ou une surface
     quelconque.
   - Exprimer l'angle solide élémentaire en coordonnées sphériques.
   - Distinguer angle solide et angle solide projeté.
   - Définir l'étendue géométrique d'un faisceau et savoir pourquoi elle se
     conserve à travers un système optique.

Avant de parler de watts, il faut savoir décrire **dans quelles directions**
part le rayonnement et **à travers quelle surface** il passe. La radiométrie
repose sur deux objets géométriques : l'**angle solide**, qui mesure un
ensemble de directions, et l'**étendue**, qui mesure un faisceau (des
positions *et* des directions).

Angle plan, angle solide
------------------------

Un angle plan :math:`\alpha` mesure l'ouverture entre deux demi-droites :
c'est la longueur de l'arc :math:`\ell` qu'il intercepte sur un cercle de
rayon :math:`r`, divisée par ce rayon. Un tour complet vaut
:math:`2\pi` radians.

L'**angle solide** :math:`\Omega` en est la généralisation à trois
dimensions : c'est l'aire :math:`A` interceptée sur une sphère de rayon
:math:`r` par un cône de sommet le centre, divisée par :math:`r^2`.

.. figure:: figures/rad_angles.png
   :width: 85%
   :align: center

   À gauche, l'angle plan :math:`\alpha = \ell/r`, en radians. À droite,
   l'angle solide :math:`\Omega = A/r^2`, en stéradians : il ne dépend pas
   de :math:`r`, seulement de l'ouverture du cône.

.. math::

   \Omega = \frac{A}{r^2} \qquad \text{(stéradian, sr)}.

L'angle solide est sans dimension, comme le radian. Quelques valeurs à
connaître :

- l'espace entier vu depuis un point : :math:`\Omega = 4\pi r^2/r^2 = 4\pi`
  sr ;
- un demi-espace (un hémisphère) : :math:`2\pi` sr ;
- une petite surface :math:`\mathrm{d}S` vue à la distance :math:`d`, dont
  la normale fait l'angle :math:`\theta` avec la ligne de visée :

  .. math::

     \mathrm{d}\Omega = \frac{\mathrm{d}S\cos\theta}{d^2}.

  Le facteur :math:`\cos\theta` traduit le fait qu'une surface vue de biais
  paraît plus petite : seule compte sa **projection** perpendiculairement à
  la ligne de visée.

.. note::

   L'angle solide sous lequel on voit un objet ne dépend que de sa forme
   apparente. La Lune et le Soleil, de tailles très différentes, sont vus
   sous presque le même angle solide (environ
   :math:`6{,}8 \times 10^{-5}` sr) : c'est ce qui rend possibles les
   éclipses totales.

Angle solide en coordonnées sphériques
--------------------------------------

Pour intégrer sur des directions, on repère une direction par son angle
**zénithal** :math:`\theta` (mesuré depuis l'axe :math:`z`, souvent la
normale à une surface) et son angle **azimutal** :math:`\varphi`.

.. figure:: figures/rad_angle_solide_spherique.png
   :width: 55%
   :align: center

   Élément d'angle solide. Le petit « rectangle » découpé sur la sphère
   unité a pour côtés :math:`\mathrm{d}\theta` (le long d'un méridien) et
   :math:`\sin\theta\,\mathrm{d}\varphi` (le long d'un parallèle, dont le
   rayon vaut :math:`\sin\theta`).

L'aire de ce rectangle sur la sphère unité donne :

.. math::

   \mathrm{d}\Omega = \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi.

On vérifie que l'intégrale sur toute la sphère vaut bien :math:`4\pi` :

.. math::

   \int_0^{2\pi}\!\!\int_0^{\pi} \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi
   = 2\pi\,\bigl[-\cos\theta\bigr]_0^{\pi} = 4\pi.

Angle solide d'un cône
~~~~~~~~~~~~~~~~~~~~~~

Pour un cône de révolution de demi-angle au sommet :math:`\theta_0`, on
intègre :math:`\theta` de 0 à :math:`\theta_0` :

.. math::

   \Omega = 2\pi\int_0^{\theta_0}\sin\theta\,\mathrm{d}\theta
   = 2\pi\,(1 - \cos\theta_0)
   \;\underset{\theta_0 \ll 1}{\approx}\; \pi\,\theta_0^2.

L'approximation des petits angles revient à confondre la calotte sphérique
avec un disque plat de rayon :math:`r\theta_0`.

Angle solide projeté
~~~~~~~~~~~~~~~~~~~~

En radiométrie, on rencontre très souvent l'intégrale de
:math:`\cos\theta\,\mathrm{d}\Omega`, car une surface reçoit ou émet
d'autant moins qu'on la regarde en incidence rasante (voir le chapitre 2).
On définit donc l'**angle solide projeté** :

.. math::

   \mathrm{d}\Omega_p = \cos\theta\,\mathrm{d}\Omega
   \qquad\Rightarrow\qquad
   \Omega_p = 2\pi\int_0^{\theta_0}\cos\theta\sin\theta\,\mathrm{d}\theta
   = \pi\sin^2\theta_0.

.. figure:: figures/rad_cone.png
   :width: 85%
   :align: center

   Angle solide :math:`\Omega` et angle solide projeté :math:`\Omega_p`
   d'un cône de demi-angle :math:`\theta_0`. Pour les petits angles, les
   deux se confondent avec :math:`\pi\theta_0^2`. Pour l'hémisphère
   (:math:`\theta_0 = 90°`), :math:`\Omega = 2\pi` mais
   :math:`\Omega_p = \pi`.

.. important::

   Le résultat :math:`\Omega_p = \pi` pour un hémisphère est à retenir : il
   est à l'origine du facteur :math:`\pi` qui relie l'exitance et la
   luminance d'une source lambertienne (:math:`M = \pi L`, chapitre 4).

Étendue géométrique
-------------------

Un faisceau lumineux n'est pas seulement un ensemble de directions : il
occupe aussi une certaine **surface**. Pour décrire le flux qui passe d'une
surface :math:`\mathrm{d}S_1` à une surface :math:`\mathrm{d}S_2`, il faut
tenir compte des deux.

.. figure:: figures/rad_etendue.png
   :width: 70%
   :align: center

   Deux surfaces élémentaires distantes de :math:`d`. Chacune est vue de
   l'autre sous un angle solide qui dépend de son inclinaison
   :math:`\theta_i` par rapport à la droite qui les joint.

Vue de :math:`\mathrm{d}S_1`, la surface :math:`\mathrm{d}S_2` occupe
l'angle solide :math:`\mathrm{d}\Omega_{2} = \mathrm{d}S_2\cos\theta_2/d^2`.
On définit l'**étendue géométrique** élémentaire du faisceau :

.. math::

   \mathrm{d}^2G = \mathrm{d}S_1\cos\theta_1\,\mathrm{d}\Omega_2
   = \frac{\mathrm{d}S_1\cos\theta_1\,\mathrm{d}S_2\cos\theta_2}{d^2}
   = \mathrm{d}S_2\cos\theta_2\,\mathrm{d}\Omega_1.

Elle s'exprime en :math:`\text{m}^2\cdot\text{sr}`. Son expression est
**symétrique** en 1 et 2 : l'étendue est une propriété du faisceau, pas de
l'une ou l'autre des surfaces. Elle mesure le « volume » qu'occupe le
faisceau dans l'espace des positions et des directions.

Pour une surface :math:`S` qui rayonne dans un cône de demi-angle
:math:`\theta_0` (petit élément orienté face au cône), l'étendue est donc
:math:`G = S\,\Omega_p = \pi S\sin^2\theta_0`.

Étendue d'un instrument d'optique
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Un instrument d'optique est limité à la fois par la taille de son **champ**
(la surface du détecteur) et par son **ouverture** (la pupille). Son
étendue est le produit des deux : c'est la quantité maximale de « faisceau »
qu'il peut accepter.

.. figure:: figures/rad_etendue_optique.png
   :width: 85%
   :align: center

   Une lentille de diamètre :math:`D` conjugue un objet de hauteur :math:`h`
   et son image :math:`h'`. Le champ diminue quand l'ouverture augmente, et
   inversement : le produit est conservé (invariant de Lagrange-Helmholtz).

Dans l'approximation de Gauss, l'**invariant de Lagrange-Helmholtz**
s'écrit :math:`n\,h\,u = n'\,h'\,u'` ; la condition des sinus d'Abbe en
donne la forme exacte pour un système aplanétique,
:math:`n\,h\sin u = n'\,h'\sin u'`. En élevant au carré et en multipliant
par :math:`\pi^2`, on obtient la conservation de l'étendue :

.. math::

   n^2\,G = n'^2\,G' \qquad\text{avec}\qquad
   G = \underbrace{\pi h^2}_{\text{champ}}\;
       \underbrace{\pi\sin^2 u}_{\text{ouverture}}.

La quantité :math:`n^2 G` s'appelle l'**étendue optique** (ou étendue
« basique »). Elle se conserve dans tout système sans pertes ; elle ne peut
qu'augmenter (diffusion, aberrations), jamais diminuer.

.. important::

   **Conséquence pratique** : on ne peut pas concentrer un faisceau dans une
   surface plus petite sans augmenter son ouverture angulaire, et
   inversement. Pour une caméra dont le pixel a l'aire :math:`A` et dont
   l'objectif ouvre à :math:`N = f/D`, :math:`\sin u' \approx 1/(2N)` et

   .. math::

      G_{\text{pixel}} \approx \frac{\pi A}{4N^2}.

   C'est cette étendue, et non la taille de l'objectif seule, qui fixe la
   quantité de lumière collectée par un pixel (chapitre 3).

Exercices
---------

Exercice 1.1 · Le Soleil vu de la Terre
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Le Soleil a un rayon :math:`R_s = 6{,}96 \times 10^8` m et se trouve à
:math:`D = 1{,}496 \times 10^{11}` m de la Terre.

1. Calculer le demi-angle apparent :math:`\alpha_s` du Soleil.
2. En déduire l'angle solide sous lequel on le voit.
3. Quelle fraction du ciel (de la sphère entière) occupe-t-il ?

.. solution::

   1. :math:`\alpha_s = R_s/D = 4{,}65 \times 10^{-3}` rad, soit
      0,27° (diamètre apparent 0,53°).
   2. L'angle est petit : :math:`\Omega = \pi\alpha_s^2 = 6{,}8 \times
      10^{-5}` sr.
   3. :math:`\Omega/(4\pi) = 5{,}4 \times 10^{-6}` : environ cinq
      millionièmes de la sphère.

Exercice 1.2 · Angle solide projeté d'un cône
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Démontrer que l'angle solide projeté d'un cône de demi-angle
   :math:`\theta_0`, d'axe la normale à la surface, vaut
   :math:`\pi\sin^2\theta_0`.
2. Montrer que, pour un objectif travaillant à l'infini avec un nombre
   d'ouverture :math:`N`, l'angle solide projeté du cône qui converge sur le
   capteur vaut :math:`\pi/(4N^2)` lorsque :math:`N` n'est pas trop petit.
3. Application : calculer l'étendue d'un pixel carré de 5 µm de côté
   derrière un objectif ouvert à :math:`N = 2`.

.. solution::

   1. :math:`\Omega_p = \int_0^{2\pi}\!\!\int_0^{\theta_0}\cos\theta\sin\theta\,
      \mathrm{d}\theta\,\mathrm{d}\varphi = 2\pi\left[\tfrac{\sin^2\theta}{2}
      \right]_0^{\theta_0} = \pi\sin^2\theta_0`.
   2. Le cône s'appuie sur la pupille de diamètre :math:`D` et converge au
      foyer, à la distance :math:`f` : :math:`\tan\theta_0 = D/(2f) =
      1/(2N)`. Pour :math:`N \gtrsim 1`, :math:`\sin\theta_0 \approx
      \tan\theta_0 = 1/(2N)`, d'où :math:`\Omega_p \approx \pi/(4N^2)`.
   3. :math:`G = A\,\Omega_p = 25 \times 10^{-12} \times \pi/16 =
      4{,}9 \times 10^{-12}\ \text{m}^2\cdot\text{sr}`.

Exercice 1.3 · Injecter une LED dans une fibre
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Une LED émet par une surface carrée de 1 mm de côté, dans tout le
demi-espace. On veut injecter sa lumière dans une fibre multimode de cœur
50 µm de diamètre et d'ouverture numérique :math:`\mathrm{ON} = 0{,}22`.

1. Calculer l'étendue de la LED et celle de la fibre (dans l'air).
2. Quelle fraction maximale du flux de la LED peut-on injecter dans la
   fibre, quel que soit le système optique de couplage ? On admettra que la
   LED émet une luminance uniforme dans toutes les directions.
3. Peut-on améliorer le couplage avec une lentille de grand diamètre ?

.. solution::

   1. LED : :math:`G_{\text{LED}} = \pi\,S\sin^2 90° = \pi \times 10^{-6}
      = 3{,}1 \times 10^{-6}\ \text{m}^2\cdot\text{sr}`. Fibre :
      :math:`G_f = \pi r^2 \times \pi\,\mathrm{ON}^2 = \pi (25 \times
      10^{-6})^2 \times \pi \times 0{,}22^2 = 3{,}0 \times 10^{-10}\
      \text{m}^2\cdot\text{sr}`.
   2. L'étendue se conserve : seule la partie du faisceau de la LED dont
      l'étendue tient dans celle de la fibre peut être transmise. Pour une
      luminance uniforme, le flux est proportionnel à l'étendue (chapitre
      3) : la fraction maximale vaut :math:`G_f/G_{\text{LED}} \approx
      10^{-4}`.
   3. Non : une lentille plus grande collecte plus de directions, mais elle
      forme une image plus grande que le cœur ou des rayons trop inclinés
      pour être guidés. Aucun système passif ne peut réduire l'étendue :
      c'est pour cela qu'on couple les fibres monomodes à des lasers, de
      très faible étendue, plutôt qu'à des LED.
