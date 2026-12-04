4 · Sources de rayonnement
==========================

.. admonition:: Objectifs
   :class: objectives

   - Définir une source lambertienne et démontrer :math:`M = \pi L`.
   - Connaître la loi de Planck et en déduire les lois de Wien et de
     Stefan-Boltzmann.
   - Utiliser l'émissivité et la loi de Kirchhoff pour décrire une source
     thermique réelle.
   - Faire un bilan radiométrique simple sur le Soleil et sur le corps
     humain.

Sources lambertiennes
---------------------

Une source est dite **lambertienne** (ou orthotrope) si sa **luminance ne
dépend pas de la direction** d'émission. C'est le cas idéal d'une surface
parfaitement diffusante : papier mat, plâtre, Spectralon, et en bonne
approximation de nombreuses LED et surfaces émissives.

Son intensité, vue de loin, vaut alors :math:`I(\theta) = L\,S\cos\theta =
I_0\cos\theta` : c'est la **loi de Lambert**. Le diagramme d'émission
correspondant, en coordonnées polaires, est un cercle tangent à la surface.

.. figure:: figures/rad_lambert.png
   :width: 90%
   :align: center

   À gauche, diagrammes d'intensité : source isotrope (tirets),
   lambertienne (:math:`\cos\theta`) et de plus en plus directives
   (:math:`\cos^n\theta`, typiques de LED avec optique). À droite, pour une
   source lambertienne, l'intensité diminue en :math:`\cos\theta` parce que
   l'aire **apparente** diminue (traits verts), alors que la luminance reste
   constante.

.. note::

   C'est pour cela qu'un disque lambertien uniformément lumineux (la pleine
   Lune, approximativement) paraît **plat** : ses bords, vus en incidence
   rasante, ont la même luminance que son centre. Le Soleil, lui, présente
   un assombrissement centre-bord : ce n'est pas une source lambertienne
   parfaite.

Exitance d'une source lambertienne
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Le flux total émis par unité de surface s'obtient en intégrant la luminance
sur l'hémisphère, pondérée par :math:`\cos\theta` :

.. figure:: figures/rad_lambert_integrale.png
   :width: 65%
   :align: center

   Calcul de l'exitance : on découpe l'hémisphère en anneaux d'angle solide
   :math:`2\pi\sin\theta\,\mathrm{d}\theta`. Chaque anneau reçoit le flux
   :math:`L\cos\theta` par unité d'angle solide (longueur des flèches).

.. math::

   M = \int_0^{2\pi}\!\!\int_0^{\pi/2} L\cos\theta\sin\theta\,
   \mathrm{d}\theta\,\mathrm{d}\varphi = \pi L.

.. important::

   Pour une source lambertienne : :math:`M = \pi L` et :math:`\Phi = \pi
   I_0`. Le facteur est :math:`\pi`, et **non** :math:`2\pi` comme on
   pourrait le croire en multipliant naïvement par l'angle solide de
   l'hémisphère : les directions rasantes contribuent peu, à cause du
   :math:`\cos\theta`.

Le rayonnement thermique
------------------------

Toute matière à une température :math:`T > 0` émet un rayonnement
électromagnétique, produit par l'agitation thermique des charges. Pour
décrire ce rayonnement, on se réfère à un objet idéal, le **corps noir**,
qui absorbe tout le rayonnement qu'il reçoit, à toutes les longueurs d'onde
et dans toutes les directions.

Un corps noir en équilibre thermique émet un rayonnement qui ne dépend que
de sa température. Sa luminance spectrale est donnée par la **loi de
Planck** :

.. math::

   L^0_\lambda(T) = \frac{2hc^2}{\lambda^5}\,
   \frac{1}{\exp\!\left(\dfrac{hc}{\lambda k_B T}\right) - 1}.

Ce rayonnement est **isotrope** : le corps noir est une source
lambertienne, et son exitance spectrale vaut :math:`M^0_\lambda = \pi
L^0_\lambda`. Une cavité isotherme percée d'un petit trou en est une très
bonne réalisation pratique.

.. figure:: figures/rad_planck.png
   :width: 70%
   :align: center

   Luminance spectrale du corps noir pour différentes températures (échelles
   logarithmiques). Les courbes ne se croisent jamais : à toute longueur
   d'onde, un corps plus chaud émet davantage. Le maximum se déplace vers
   les courtes longueurs d'onde quand :math:`T` augmente (tirets). La bande
   grise est le domaine visible.

Deux lois découlent de la loi de Planck.

**Loi de déplacement de Wien.** Le maximum de :math:`L^0_\lambda` est
atteint pour

.. math::

   \lambda_{\max}\,T = b = 2898\ \mu\text{m}\cdot\text{K}.

Le Soleil (5772 K) émet son maximum vers 0,50 µm, dans le visible ; un corps
à température ambiante (300 K) vers 10 µm, dans l'infrarouge thermique.

**Loi de Stefan-Boltzmann.** En intégrant la loi de Planck sur toutes les
longueurs d'onde :

.. math::

   M^0(T) = \int_0^\infty \pi L^0_\lambda\,\mathrm{d}\lambda = \sigma T^4,
   \qquad \sigma = \frac{2\pi^5 k_B^4}{15 h^3 c^2}
   = 5{,}67 \times 10^{-8}\ \text{W}\cdot\text{m}^{-2}\cdot\text{K}^{-4}.

Doubler la température multiplie la puissance émise par 16.

.. note::

   Deux approximations sont utiles. Aux grandes longueurs d'onde
   (:math:`hc/\lambda \ll k_B T`), :math:`L^0_\lambda \approx 2ck_BT/
   \lambda^4` (loi de **Rayleigh-Jeans**) : la luminance devient
   proportionnelle à la température, ce qui est à la base de la radiométrie
   micro-onde. Aux courtes longueurs d'onde, l'exponentielle domine (loi de
   **Wien**) : la luminance est très sensible à la température, ce qu'on
   exploite en pyrométrie.

Émissivité et loi de Kirchhoff
------------------------------

Un corps réel émet moins qu'un corps noir à la même température. On définit
son **émissivité** spectrale et directionnelle :

.. math::

   \varepsilon(\lambda, \theta, T) = \frac{L_\lambda(\lambda, \theta, T)}
   {L^0_\lambda(\lambda, T)} \le 1.

- Un **corps gris** a une émissivité indépendante de :math:`\lambda` :
  son spectre a la forme de celui du corps noir, réduite d'un facteur
  :math:`\varepsilon`.
- Un **émetteur sélectif** a une émissivité qui varie avec :math:`\lambda`
  (gaz, semi-conducteurs, matériaux à bandes d'absorption).

.. figure:: figures/rad_emissivite.png
   :width: 70%
   :align: center

   Trois corps à la même température (1200 K) : corps noir, corps gris
   d'émissivité 0,6, et émetteur sélectif dont l'émissivité (pointillés,
   échelle de droite) présente un pic vers 2 µm.

La **loi de Kirchhoff** relie émission et absorption : à l'équilibre
thermique, pour chaque longueur d'onde et chaque direction,

.. math::

   \varepsilon(\lambda, \theta) = \alpha(\lambda, \theta).

**Un bon absorbant est un bon émetteur.** Pour un corps opaque
(:math:`\tau = 0`), :math:`\alpha = 1 - \rho` : un métal poli, très
réfléchissant, émet peu (:math:`\varepsilon \approx 0{,}02` à
:math:`0{,}1`), alors que la peau, l'eau ou une peinture mate ont une
émissivité supérieure à 0,9 dans l'infrarouge thermique, même si elles
paraissent de couleurs différentes dans le visible.

.. warning::

   L'émissivité dépend de la longueur d'onde. La neige est blanche (peu
   absorbante) dans le visible mais presque noire (:math:`\varepsilon
   \approx 0{,}98`) vers 10 µm. En thermographie, ignorer l'émissivité est
   la première source d'erreur de mesure de température.

Le Soleil, un corps noir à 5772 K
---------------------------------

En première approximation, le Soleil rayonne comme un corps noir à la
température effective :math:`T_\odot = 5772` K.

.. figure:: figures/rad_soleil.png
   :width: 80%
   :align: center

   Le Soleil, de rayon :math:`R_s`, vu de la Terre à la distance
   :math:`D_{TS}` sous le demi-angle :math:`\alpha_s = R_s/D_{TS}`.

Sa luminance vaut :math:`L_\odot = \sigma T_\odot^4/\pi`, et la Terre le
voit sous l'angle solide projeté :math:`\pi\alpha_s^2`. L'éclairement hors
atmosphère est donc

.. math::

   E_s = L_\odot\,\pi\alpha_s^2 = \sigma T_\odot^4
   \left(\frac{R_s}{D_{TS}}\right)^2 \approx 1361\ \text{W}\cdot\text{m}^{-2},

c'est la **constante solaire**. Au sol, l'absorption et la diffusion
atmosphériques la réduisent à environ :math:`1000\ \text{W}\cdot\text{m}^{-2}` par
ciel clair.

Autres sources
--------------

.. list-table::
   :header-rows: 1
   :widths: 22 39 39

   * - Source
     - Caractéristiques radiométriques
     - Usage typique
   * - Lampe halogène
     - Corps gris vers 3000 K, spectre continu, environ 6 % du flux dans le
       visible.
     - Étalonnage (lampes de référence), spectroscopie.
   * - LED
     - Bande étroite (20 à 50 nm), émission proche de lambertienne,
       luminance modérée.
     - Éclairage, photothérapie, oxymétrie.
   * - Laser
     - Très faible étendue (proche de :math:`\lambda^2`), luminance
       considérable.
     - Couplage dans les fibres, focalisation, interférométrie.
   * - Corps noir de laboratoire
     - Cavité à température contrôlée, :math:`\varepsilon > 0{,}99`.
     - Étalonnage des caméras infrarouges.

Exercices
---------

Exercice 4.1 · Bilan radiatif du Soleil
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Le Soleil est assimilé à un corps noir de température :math:`T_\odot =
5772` K, de rayon :math:`R_s = 6{,}96 \times 10^{8}` m, situé à
:math:`D_{TS} = 1{,}496 \times 10^{11}` m de la Terre.

1. Calculer son exitance et sa luminance.
2. À quelle longueur d'onde émet-il le plus ?
3. Retrouver la constante solaire.
4. Quelle fraction de son rayonnement est émise entre 400 et 700 nm ? On
   donne le résultat d'une intégration numérique : 37 %. Comparer avec une
   lampe à incandescence à 2800 K (6 %). Commenter.

.. solution::

   1. :math:`M = \sigma T^4 = 6{,}29 \times 10^{7}\ \text{W}\cdot\text{m}^{-2}` et
      :math:`L = M/\pi = 2{,}0 \times 10^{7}\ \text{W}\cdot\text{m}^{-2}\cdot\text{sr}^{-1}`.
   2. :math:`\lambda_{\max} = 2898/5772 = 0{,}50` µm (bleu-vert).
   3. :math:`E_s = M\,(R_s/D_{TS})^2 = 6{,}29 \times 10^7 \times (4{,}65
      \times 10^{-3})^2 = 1361\ \text{W}\cdot\text{m}^{-2}`.
   4. Le Soleil émet plus du tiers de son flux dans le visible, une lampe à
      incandescence seulement 6 % : le reste part en infrarouge. C'est
      pourquoi l'incandescence est une source d'éclairage très peu
      efficace (chapitre 6). Notre œil est adapté au maximum d'émission du
      Soleil.

Exercice 4.2 · Le corps humain rayonne
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La peau, à 310 K, a une émissivité :math:`\varepsilon = 0{,}98` dans
l'infrarouge. Un adulte a une surface corporelle d'environ 1,8 m².

1. À quelle longueur d'onde le corps humain émet-il le plus ?
2. Quelle puissance émet-il par rayonnement ?
3. La pièce est à 293 K. Quelle est la puissance **nette** perdue par
   rayonnement ? Comparer avec le métabolisme de base (environ 80 W) et
   commenter.

.. solution::

   1. :math:`\lambda_{\max} = 2898/310 = 9{,}3` µm.
   2. :math:`P = \varepsilon\sigma T^4 S = 0{,}98 \times 5{,}67 \times
      10^{-8} \times 310^4 \times 1{,}8 \approx 920` W.
   3. Le corps absorbe aussi le rayonnement des murs (Kirchhoff :
      :math:`\alpha = \varepsilon`) : :math:`P_{\text{net}} =
      \varepsilon\sigma S (T^4 - T_a^4) \approx 190` W. C'est plus que le
      métabolisme de base : les vêtements réduisent fortement cette perte,
      en rayonnant à une température plus basse que la peau. On a aussi
      surestimé la surface qui rayonne vers la pièce : une partie du corps
      (entre les bras et le tronc, par exemple) se fait face à elle-même.

Exercice 4.3 · Pourquoi les caméras thermiques travaillent entre 8 et 14 µm
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Une intégration numérique de la loi de Planck à 300 K indique qu'un corps
noir émet 38 % de son flux entre 8 et 14 µm, et 1,3 % entre 3 et 5 µm.

1. Pourquoi choisir la bande 8 à 14 µm pour observer des objets à
   température ambiante ? Quelle autre contrainte impose ces deux bandes ?
2. Montrer que, près de :math:`\lambda = 10` µm et :math:`T = 300` K, une
   variation de 1 K produit une variation relative de luminance spectrale
   d'environ 1,6 %. On donne :math:`hc/k_B = 14\,388` µm·K.

.. solution::

   1. C'est dans cette bande qu'un objet à 300 K émet le plus : le signal y
      est 30 fois plus fort qu'entre 3 et 5 µm. Ces deux bandes sont en
      outre des **fenêtres de transmission de l'atmosphère** (en dehors,
      la vapeur d'eau et le :math:`\text{CO}_2` absorbent).
   2. Avec :math:`x = hc/(\lambda k_B T) = 14\,388/(10 \times 300) = 4{,}80`,
      :math:`\dfrac{1}{L}\dfrac{\partial L}{\partial T} = \dfrac{x}{T}\,
      \dfrac{e^x}{e^x - 1} = \dfrac{4{,}80}{300} \times 1{,}008 = 0{,}016\
      \text{K}^{-1}`. Une caméra dont le bruit vaut 0,05 % du signal
      distingue donc des écarts de 0,03 K environ.
