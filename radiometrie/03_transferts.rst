3 · Transferts de flux
======================

.. admonition:: Objectifs
   :class: objectives

   - Démontrer et utiliser la conservation de la luminance le long d'un
     faisceau.
   - Calculer l'éclairement produit par une source ponctuelle (loi en
     inverse du carré et en :math:`\cos^3\theta`) et par une source
     étendue.
   - Savoir quand une source peut être considérée comme ponctuelle.
   - Utiliser le facteur de forme entre deux surfaces.
   - Établir l'équation de la caméra et la chute d'éclairement en
     :math:`\cos^4\theta` dans le champ.

Conservation de la luminance
----------------------------

Considérons un faisceau qui va de :math:`\mathrm{d}S_1` à
:math:`\mathrm{d}S_2`, dans un milieu homogène, transparent et sans
diffusion. Le flux qui quitte :math:`\mathrm{d}S_1` vers
:math:`\mathrm{d}S_2` s'écrit avec la luminance :math:`L_1` de la source ;
celui qui arrive sur :math:`\mathrm{d}S_2` en provenance de
:math:`\mathrm{d}S_1` s'écrit avec la luminance :math:`L_2` mesurée au
niveau du récepteur :

.. math::

   \mathrm{d}^2\Phi = L_1\,\mathrm{d}^2G = L_2\,\mathrm{d}^2G.

Comme le milieu ne perd pas d'énergie, les deux flux sont égaux ; et comme
l'étendue :math:`\mathrm{d}^2G` est la même vue des deux côtés (chapitre 1),
on obtient :math:`L_1 = L_2`.

.. figure:: figures/rad_conservation.png
   :width: 95%
   :align: center

   À gauche, conservation de la luminance le long d'un tube de rayons : la
   même étendue relie les deux surfaces, donc la même luminance. À droite,
   à la traversée d'un dioptre, le faisceau réfracté est plus étroit
   angulairement dans le milieu le plus réfringent : c'est
   :math:`L/n^2` qui se conserve.

.. important::

   **Dans un milieu homogène sans pertes, la luminance se conserve le long
   d'un rayon.** À la traversée d'un dioptre, c'est la **luminance basique**
   :math:`L/n^2` qui se conserve (aux pertes par réflexion près), comme
   l'étendue optique :math:`n^2G`.

Cette propriété a une conséquence de la vie courante : **la brillance
apparente d'une surface ne dépend pas de la distance**. Un mur blanc paraît
aussi lumineux de près que de loin : en s'éloignant, l'œil reçoit moins de
flux, mais l'image rétinienne du mur est plus petite dans la même
proportion, et l'éclairement de la rétine (la sensation de luminosité) ne
change pas.

Elle a aussi une conséquence fondamentale pour les instruments : **aucun
système optique passif ne peut augmenter la luminance**. Une loupe concentre
le flux solaire sur une petite tache, mais la luminance de cette tache, vue
depuis la loupe, reste au plus celle du Soleil (exercice 3.4).

Source ponctuelle : loi en inverse du carré
-------------------------------------------

Une source ponctuelle d'intensité :math:`I` éclaire une petite surface
:math:`\mathrm{d}S` à la distance :math:`r`, dont la normale fait l'angle
:math:`\theta` avec la direction de la source. La surface est vue sous
l'angle solide :math:`\mathrm{d}\Omega = \mathrm{d}S\cos\theta/r^2` et
reçoit :math:`\mathrm{d}\Phi = I\,\mathrm{d}\Omega`, d'où :

.. math::

   E = \frac{I\cos\theta}{r^2}.

C'est la **loi de Bouguer** : l'éclairement décroît comme l'inverse du
carré de la distance, et il est maximal en incidence normale.

.. figure:: figures/rad_inverse_carre.png
   :width: 90%
   :align: center

   Source ponctuelle à la hauteur :math:`h` au-dessus d'un plan. En un point
   décalé de :math:`x`, la distance augmente (:math:`r = h/\cos\theta`) et
   l'incidence devient oblique : les deux effets se combinent en
   :math:`\cos^3\theta`.

Pour un plan à la distance :math:`h` de la source, :math:`r = h/\cos\theta`,
et l'éclairement varie le long du plan comme

.. math::

   E(x) = \frac{I\cos^3\theta}{h^2}, \qquad \cos\theta = \frac{h}{\sqrt{h^2+x^2}}.

Si de plus la source est un petit élément plan parallèle au plan éclairé et
lambertien (:math:`I(\theta) = I_0\cos\theta`, chapitre 4), on obtient une
décroissance en :math:`\cos^4\theta`, encore plus rapide.

Source étendue
--------------

Quand la source n'est plus petite devant la distance, il faut intégrer sa
luminance sur l'angle solide sous lequel le récepteur la voit :

.. math::

   E = \int_{\text{source}} L\cos\theta\,\mathrm{d}\Omega.

Si la luminance :math:`L` est uniforme, :math:`E = L\,\Omega_p`, où
:math:`\Omega_p` est l'angle solide **projeté** sous lequel le récepteur
voit la source. **L'éclairement ne dépend que de la luminance de la source et
de sa taille apparente.**

Disque lambertien
~~~~~~~~~~~~~~~~~

Pour un disque de rayon :math:`R` et de luminance :math:`L` uniforme, vu
depuis un point de son axe à la distance :math:`d` sous le demi-angle
:math:`\alpha`, le résultat de l'exercice 1.2 donne directement :

.. math::

   E = \pi L\sin^2\alpha = \pi L\,\frac{R^2}{R^2 + d^2}.

.. figure:: figures/rad_disque.png
   :width: 90%
   :align: center

   Éclairement sur l'axe d'un disque de luminance uniforme. Loin du disque,
   on retrouve la loi en inverse du carré d'une source ponctuelle
   d'intensité :math:`I = \pi R^2 L` (tirets). Tout près, l'éclairement
   tend vers :math:`\pi L` : le récepteur voit un demi-espace entièrement
   lumineux.

.. note::

   **Quand une source est-elle ponctuelle ?** L'écart relatif entre la
   formule exacte et l'approximation ponctuelle vaut :math:`(R/d)^2` :
   il est inférieur à 1 % dès que :math:`d > 10R`, c'est-à-dire à une
   distance supérieure à cinq fois le diamètre de la source. C'est la
   « règle des cinq diamètres » utilisée en métrologie.

Facteur de forme
----------------

Pour deux surfaces finies :math:`S_1` et :math:`S_2`, si :math:`S_1` est
lambertienne et de luminance uniforme, le flux qu'elle envoie sur
:math:`S_2` s'écrit avec l'étendue totale :math:`G_{12}` du faisceau qui
les relie :

.. math::

   \Phi_{1\to 2} = L_1\,G_{12}, \qquad
   G_{12} = \int_{S_1}\!\int_{S_2}
   \frac{\cos\theta_1\cos\theta_2}{d^2}\,\mathrm{d}S_1\,\mathrm{d}S_2.

Comme le flux total émis par :math:`S_1` vaut :math:`\pi L_1 S_1`, la
fraction de ce flux qui atteint :math:`S_2` est le **facteur de forme** :

.. math::

   F_{1\to 2} = \frac{G_{12}}{\pi S_1}, \qquad
   S_1 F_{1\to 2} = S_2 F_{2\to 1} \quad\text{(réciprocité)}.

Il ne dépend que de la géométrie. Il est très utilisé en thermique
(échanges radiatifs entre parois) et en éclairagisme.

.. figure:: figures/rad_facteur_forme.png
   :width: 90%
   :align: center

   Facteur de forme entre deux disques coaxiaux parallèles, en fonction de
   leur écartement :math:`h`. Il tend vers :math:`(R_2/R_1)^2` (ou 1 si
   :math:`R_2 \ge R_1`) quand les disques se touchent, et décroît comme
   :math:`R_2^2/h^2` à grande distance.

L'équation de la caméra
-----------------------

Un objectif de diamètre :math:`D` et de focale :math:`f` forme l'image d'une
scène lointaine de luminance :math:`L`. Quel est l'éclairement :math:`E'`
dans le plan du capteur ?

.. figure:: figures/rad_camera.png
   :width: 95%
   :align: center

   Formation d'image par un objectif. Sur l'axe (en bleu), le capteur voit
   la pupille sous un cône de demi-angle :math:`u'` avec :math:`\sin u'
   \approx 1/(2N)`. Dans le champ (en vert), la pupille est vue de biais et
   plus loin : l'éclairement chute en :math:`\cos^4\theta` (à droite).

Par conservation de la luminance, chaque point de la pupille, vu depuis le
capteur, a la luminance :math:`\tau L` de la scène, où :math:`\tau` est la
transmission de l'objectif. Le capteur voit donc une source étendue (la
pupille) de luminance :math:`\tau L` sous l'angle solide projeté
:math:`\pi\sin^2 u'`. Pour un objet lointain, :math:`\sin u' \approx
D/(2f) = 1/(2N)` :

.. math::

   \boxed{E' = \pi\,\tau\,L\sin^2 u' \approx \frac{\pi\,\tau\,L}{4N^2}}

C'est l'**équation de la caméra**. Elle appelle trois remarques :

- l'éclairement de l'image ne dépend **pas de la distance** de l'objet,
  seulement de sa luminance (on retrouve la conservation de la luminance) ;
- il varie comme :math:`1/N^2` : passer de :math:`N = 2{,}8` à
  :math:`N = 4` (un « diaphragme » de plus) divise l'éclairement par 2 ;
  c'est pour cela que la série des nombres d'ouverture progresse d'un
  facteur :math:`\sqrt{2}` ;
- elle ne dépend pas de la focale seule : à :math:`N` égal, un
  téléobjectif et un grand-angle donnent la même exposition.

Pour un point du champ vu sous l'angle :math:`\theta`, trois effets
réduisent l'éclairement : la pupille est vue de biais (:math:`\cos\theta`),
elle est plus loin (:math:`\cos^2\theta`) et le capteur est éclairé
obliquement (:math:`\cos\theta`). D'où la **loi en** :math:`\cos^4\theta`,
appelée aussi vignettage naturel, à laquelle s'ajoute éventuellement le
vignettage mécanique par les montures.

Exercices
---------

Exercice 3.1 · Lampe au-dessus d'une table
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Une petite lampe isotrope d'intensité :math:`I = 2\ \text{W}\cdot\text{sr}^{-1}` est
suspendue à 2 m au-dessus d'une table.

1. Calculer l'éclairement sur la table, à la verticale de la lampe.
2. Calculer l'éclairement en un point de la table situé à 2 m de cette
   verticale.
3. Quel est le flux total émis par la lampe ?

.. solution::

   1. :math:`E_0 = I/h^2 = 2/4 = 0{,}5\ \text{W}\cdot\text{m}^{-2}`.
   2. :math:`\theta = 45°`, donc :math:`E = E_0\cos^3 45° = 0{,}5 \times
      0{,}354 = 0{,}18\ \text{W}\cdot\text{m}^{-2}`.
   3. Source isotrope : :math:`\Phi = 4\pi I = 25` W.

Exercice 3.2 · Quand une source est-elle ponctuelle ?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. À partir de l'expression exacte de l'éclairement sur l'axe d'un disque
   lambertien, retrouver la loi en inverse du carré à grande distance et
   identifier l'intensité équivalente.
2. À partir de quelle distance l'erreur commise en traitant le disque comme
   ponctuel est-elle inférieure à 1 % ?

.. solution::

   1. Pour :math:`d \gg R`, :math:`E = \pi L R^2/(R^2+d^2) \approx \pi L
      R^2/d^2 = I/d^2` avec :math:`I = \pi R^2 L = L S` : c'est bien
      l'intensité, dans l'axe, d'une source lambertienne de surface
      :math:`S`.
   2. Le rapport exact/approché vaut :math:`d^2/(R^2+d^2) = 1/(1 +
      R^2/d^2)`. L'erreur est inférieure à 1 % si :math:`R^2/d^2 < 0{,}01`,
      soit :math:`d > 10R` (cinq diamètres).

Exercice 3.3 · Exposition d'un capteur
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Une feuille de papier blanc, lambertienne, de réflectance
:math:`\rho = 0{,}9`, est éclairée en incidence normale par le Soleil
(:math:`E = 1000\ \text{W}\cdot\text{m}^{-2}`). On la photographie avec un objectif
ouvert à :math:`N = 4`, de transmission :math:`\tau = 0{,}9`. Pour une
surface lambertienne, :math:`L = \rho E/\pi` (chapitre 5).

1. Calculer la luminance de la feuille.
2. Calculer l'éclairement au centre du capteur.
3. Un pixel mesure :math:`4 \times 4` µm². Calculer la puissance qu'il
   reçoit, puis le nombre de photons (à 550 nm) reçus pendant 1 ms.
   Sachant qu'un pixel sature vers 10 000 électrons, que faut-il faire ?
4. Quel est l'éclairement pour un point du champ vu à 30° de l'axe ?

.. solution::

   1. :math:`L = 0{,}9 \times 1000/\pi = 286\ \text{W}\cdot\text{m}^{-2}\cdot\text{sr}^{-1}`.
   2. :math:`E' = \pi\tau L/(4N^2) = \pi \times 0{,}9 \times 286/64 =
      12{,}7\ \text{W}\cdot\text{m}^{-2}`.
   3. :math:`P = E' A = 12{,}7 \times 1{,}6 \times 10^{-11} = 2{,}0 \times
      10^{-10}` W. En 1 ms : :math:`2{,}0 \times 10^{-13}` J, soit
      :math:`2{,}0 \times 10^{-13}/3{,}6 \times 10^{-19} \approx 5{,}6 \times
      10^5` photons. C'est 50 fois trop : il faut fermer le diaphragme
      (:math:`N = 16` divise par 16), raccourcir la pose (1/10 000 s), ou
      ajouter une densité neutre.
   4. :math:`\cos^4 30° = 0{,}56` : :math:`E' = 7{,}1\ \text{W}\cdot\text{m}^{-2}`.

Exercice 3.4 · Peut-on dépasser la température du Soleil avec une loupe ?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Une loupe de diamètre :math:`D = 10` cm et de focale :math:`f = 10` cm
forme l'image du Soleil (demi-angle apparent :math:`\alpha_s = 4{,}65 \times
10^{-3}` rad) ; l'éclairement solaire vaut :math:`1000\ \text{W}\cdot\text{m}^{-2}`.

1. Calculer le flux collecté et le diamètre de l'image du Soleil. En
   déduire l'éclairement moyen dans la tache.
2. Quelle température d'équilibre atteindrait un petit corps noir placé
   dans la tache, s'il ne perdait de l'énergie que par rayonnement (loi de
   Stefan-Boltzmann, :math:`M = \sigma T^4`, chapitre 4) ?
3. Montrer, avec la conservation de la luminance, qu'aucun système optique
   ne peut produire un éclairement supérieur à :math:`\pi L_\odot =
   \sigma T_\odot^4`. Conclure.

.. solution::

   1. :math:`\Phi = 1000 \times \pi (0{,}05)^2 = 7{,}9` W. Diamètre de
      l'image : :math:`2 f\alpha_s = 0{,}93` mm. Éclairement :
      :math:`E = \Phi/(\pi (0{,}465 \times 10^{-3})^2) = 1{,}2 \times 10^{7}\
      \text{W}\cdot\text{m}^{-2}`.
   2. À l'équilibre, :math:`\sigma T^4 = E` : :math:`T = (1{,}2 \times 10^7/
      5{,}67 \times 10^{-8})^{1/4} \approx 3800` K.
   3. Vu depuis la tache, chaque point de la loupe a au plus la luminance du
      Soleil. Même si la loupe occupait tout le demi-espace, l'éclairement
      ne dépasserait pas :math:`\pi L_\odot = \sigma T_\odot^4`. Le corps
      placé dans la tache ne peut donc pas devenir plus chaud que la surface
      du Soleil (environ 5800 K) : c'est une forme du deuxième principe de
      la thermodynamique. Ici, :math:`\sin^2 u' = 0{,}2` limite la
      température à environ 3900 K, en accord avec la question 2.
