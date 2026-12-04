7 · Détection et chaîne de mesure
=================================

.. admonition:: Objectifs
   :class: objectives

   - Distinguer détecteurs thermiques et quantiques, et calculer la
     sensibilité d'une photodiode.
   - Identifier les sources de bruit et calculer un rapport signal sur
     bruit.
   - Définir la puissance équivalente de bruit (NEP) et la détectivité.
   - Établir le bilan complet d'une chaîne de mesure radiométrique.
   - Comprendre le principe de l'étalonnage et de la traçabilité.

Deux familles de détecteurs
---------------------------

Un détecteur convertit un flux optique en signal électrique. On distingue
deux grandes familles.

- Les **détecteurs thermiques** (thermopiles, bolomètres,
  pyroélectriques) mesurent l'échauffement produit par le rayonnement
  absorbé. Leur réponse est **indépendante de la longueur d'onde** tant que
  l'absorbant est noir. Ils sont lents et peu sensibles, mais servent de
  référence en puissance (radiomètres absolus) et équipent les caméras
  infrarouges non refroidies (microbolomètres).
- Les **détecteurs quantiques** (photodiodes, photomultiplicateurs,
  capteurs CCD et CMOS) convertissent chaque photon absorbé en
  photoélectron, avec une probabilité :math:`\eta` appelée **rendement
  quantique**. Ils sont rapides et sensibles, mais ne répondent qu'aux
  photons d'énergie supérieure au gap :math:`E_g` du matériau, c'est-à-dire
  pour :math:`\lambda < \lambda_c = hc/E_g`.

Sensibilité
-----------

La **sensibilité** (*responsivity*) :math:`\mathcal{R}` est le rapport
entre le signal électrique et le flux incident. Pour un détecteur quantique
qui délivre un courant, chaque photon d'énergie :math:`hc/\lambda` produit
:math:`\eta` électron de charge :math:`e` en moyenne :

.. math::

   \mathcal{R}(\lambda) = \frac{i}{\Phi} = \frac{\eta\,e\,\lambda}{hc}
   \approx \eta\,\frac{\lambda\ [\mu\text{m}]}{1{,}24}\ \ \text{A/W}.

.. figure:: figures/rad_responsivite.png
   :width: 70%
   :align: center

   Sensibilité d'un détecteur quantique idéal (:math:`\eta = 1`, tirets),
   d'une photodiode silicium réelle (bleu) et d'un détecteur thermique
   (orange). La sensibilité d'un détecteur quantique croît avec
   :math:`\lambda` (plus de photons par watt) puis s'effondre au-delà de la
   longueur d'onde de coupure :math:`\lambda_c` (1,1 µm pour le
   silicium).

Les bruits
----------

Même sous un flux parfaitement constant, le signal fluctue. Les principales
sources de bruit sont :

- le **bruit de photons** (bruit de grenaille, *shot noise*) : les photons
  arrivent de façon aléatoire, selon une loi de Poisson. Si un pixel reçoit
  en moyenne :math:`N_s` photoélectrons, l'écart type vaut
  :math:`\sqrt{N_s}`. Pour un courant :math:`i` mesuré dans une bande
  passante :math:`B`, :math:`\sigma_i = \sqrt{2 e i B}` ;
- le **bruit du courant d'obscurité** : les porteurs générés
  thermiquement, en l'absence de lumière (:math:`N_d` électrons pendant le
  temps de pose), ont eux aussi un bruit de Poisson :math:`\sqrt{N_d}` ;
- le **bruit thermique** (Johnson) de la résistance de charge :
  :math:`\sigma_i = \sqrt{4k_B T B/R}` ;
- le **bruit de lecture** :math:`\sigma_r` de l'électronique d'un capteur
  d'image, en électrons.

Les bruits indépendants s'ajoutent **quadratiquement**. Pour un pixel :

.. math::

   \mathrm{SNR} = \frac{N_s}{\sqrt{N_s + N_d + \sigma_r^2}}.

.. figure:: figures/rad_snr.png
   :width: 70%
   :align: center

   Rapport signal sur bruit d'un pixel en fonction du signal, avec
   :math:`N_d = 50` électrons et :math:`\sigma_r = 10` électrons. À faible
   flux, le bruit du détecteur domine et le SNR croît comme :math:`N_s`. À
   fort flux, le bruit de photons domine et le SNR croît comme
   :math:`\sqrt{N_s}` : c'est la **limite fondamentale** de toute mesure
   de lumière.

.. important::

   En régime limité par le bruit de photons, pour **doubler** le SNR il faut
   **quadrupler** le nombre de photons collectés : quatre fois plus de
   temps de pose, ou un nombre d'ouverture divisé par deux. Il ne sert à rien
   d'améliorer l'électronique : seule l'étendue, la transmission et le
   rendement quantique comptent.

NEP et détectivité
------------------

La **puissance équivalente de bruit** (NEP, *noise equivalent power*) est
le flux qui produit un signal égal au bruit (SNR = 1), ramené à une bande
passante de 1 Hz. Pour une photodiode limitée par son courant d'obscurité
:math:`i_d` :

.. math::

   \mathrm{NEP} = \frac{\sqrt{2 e i_d}}{\mathcal{R}} \qquad
   (\text{W}/\sqrt{\text{Hz}}).

Plus la NEP est faible, meilleur est le détecteur. Pour comparer des
détecteurs de tailles différentes, on utilise la **détectivité
spécifique** :math:`D^* = \sqrt{A\,B}/\mathrm{NEP}`, en
:math:`\text{cm}\cdot\text{Hz}^{1/2}\cdot\text{W}^{-1}` (unité appelée *jones*), qui
compense le fait que le courant d'obscurité croît avec l'aire :math:`A`.

La chaîne de mesure complète
----------------------------

Tous les chapitres se rejoignent dans le **bilan radiométrique** d'un
instrument : combien de comptes numériques mesure-t-on, pour une scène de
luminance donnée ?

.. figure:: figures/rad_chaine.png
   :width: 100%
   :align: center

   Chaîne de mesure : (1) la source, décrite par sa luminance spectrale ;
   (2) la transmission du milieu traversé (atmosphère, tissu, eau) ;
   (3) l'instrument, caractérisé par son étendue et sa transmission ;
   (4) le détecteur et sa sensibilité ; (5) l'électronique, qui convertit
   les électrons en comptes numériques (ADU) avec le gain :math:`g`.

En combinant :math:`\mathrm{d}\Phi = L\,G` (chapitre 2), la conservation de
la luminance (chapitre 3) et la sensibilité du détecteur, le signal vaut :

.. math::

   S = g\,t_{\text{int}}\int G\,\tau_a(\lambda)\,\tau_o(\lambda)\,
   \frac{\eta(\lambda)\,\lambda}{hc}\,L_\lambda\,\mathrm{d}\lambda
   \qquad (\text{ADU}),

où :math:`t_{\text{int}}` est le temps d'intégration et :math:`g` le gain
de conversion (ADU par électron). Pour une caméra, l'étendue d'un pixel
vaut :math:`G = \pi A/(4N^2)`. Cette formule permet de **dimensionner** un
instrument : choisir :math:`N`, :math:`t_{\text{int}}` et le capteur pour
obtenir le SNR voulu sans saturer.

Étalonnage
----------

En pratique, on connaît mal chaque facteur de la chaîne (transmission
réelle de l'optique, rendement quantique, gain). **Étalonner** un
instrument, c'est mesurer directement le rapport entre la grandeur physique
et le signal, à l'aide d'une source de référence :

.. math::

   k = \frac{L_{\text{ref}}}{S_{\text{ref}} - S_{\text{obs}}}, \qquad
   L = k\,(S - S_{\text{obs}}),

où :math:`S_{\text{obs}}` est le signal d'obscurité, mesuré source
occultée.

.. figure:: figures/rad_etalonnage.png
   :width: 95%
   :align: center

   Chaîne de traçabilité : (1) une référence primaire (point fixe de
   température, comme la fusion de l'or, ou radiomètre cryogénique) ;
   (2) un corps noir dont la luminance est connue par la loi de Planck ;
   (3) une source de transfert (lampe étalon, sphère intégrante) ;
   (4) l'étalonnage de l'instrument ; (5) la mesure.

Chaque maillon ajoute une incertitude : une mesure radiométrique absolue
atteint rarement mieux que 1 à 2 %, alors qu'une mesure **relative**
(comparaison de deux signaux avec le même instrument) peut être bien plus
précise. On peut aussi étalonner en relatif (uniformité des pixels, *flat
field*) avec une sphère intégrante, et en spectre avec des lampes à raies.

Exercices
---------

Exercice 7.1 · Photodiode silicium
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Une photodiode silicium a un rendement quantique de 0,8 à 850 nm et un
courant d'obscurité de 1 nA. Elle reçoit 1 µW, et on mesure son courant
dans une bande passante de 1 kHz avec une résistance de charge de 1 MΩ à
300 K.

1. Calculer sa sensibilité et le photocourant.
2. Calculer le bruit de photons et le bruit thermique. Lequel domine ?
   Calculer le SNR.
3. Calculer la NEP de la photodiode.

.. solution::

   1. :math:`\mathcal{R} = 0{,}8 \times 0{,}85/1{,}24 = 0{,}55` A/W, donc
      :math:`i = 0{,}55` µA.
   2. Grenaille : :math:`\sqrt{2 \times 1{,}6 \times 10^{-19} \times 5{,}5
      \times 10^{-7} \times 10^3} = 1{,}3 \times 10^{-11}` A. Thermique :
      :math:`\sqrt{4 \times 1{,}38 \times 10^{-23} \times 300 \times 10^3/
      10^6} = 4{,}1 \times 10^{-12}` A. Le bruit de photons domine, et
      :math:`\mathrm{SNR} \approx 5{,}5 \times 10^{-7}/1{,}4 \times
      10^{-11} \approx 4 \times 10^4`.
   3. :math:`\mathrm{NEP} = \sqrt{2 \times 1{,}6 \times 10^{-19} \times
      10^{-9}}/0{,}55 = 3{,}3 \times 10^{-14}\ \text{W}/\sqrt{\text{Hz}}`.

Exercice 7.2 · SNR d'un pixel
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Un capteur a un bruit de lecture de 5 électrons ; pendant la pose, le
courant d'obscurité produit 20 électrons par pixel.

1. Calculer le SNR pour un signal de 5000 électrons, puis de 50 électrons.
2. Dans chaque cas, quel bruit domine ? Comment améliorer la mesure ?

.. solution::

   1. :math:`5000/\sqrt{5000 + 20 + 25} = 70` et
      :math:`50/\sqrt{50 + 20 + 25} = 5{,}1`.
   2. À 5000 électrons, le bruit de photons domine (:math:`\sqrt{5000}
      \approx 71`) : seule une collecte plus importante de lumière améliore
      le SNR. À 50 électrons, bruit de lecture et d'obscurité pèsent autant
      que le bruit de photons : on peut refroidir le capteur, regrouper des
      pixels (*binning*) ou allonger la pose.

Exercice 7.3 · Étalonnage d'un spectroradiomètre
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

À 600 nm, une source de référence a une luminance spectrale de
:math:`10\ \text{W}\cdot\text{m}^{-2}\cdot\text{sr}^{-1}\cdot\text{µm}^{-1}`. L'instrument
indique 20 000 ADU face à la référence et 500 ADU source occultée.

1. Calculer le coefficient d'étalonnage.
2. Face à une scène inconnue, l'instrument indique 8000 ADU. Calculer sa
   luminance spectrale.
3. La référence est connue à 2 % près et les signaux à 0,5 % près.
   Estimer l'incertitude sur le résultat.

.. solution::

   1. :math:`k = 10/(20\,000 - 500) = 5{,}13 \times 10^{-4}` unités de
      luminance par ADU.
   2. :math:`L = k\,(8000 - 500) = 3{,}85\ \text{W}\cdot\text{m}^{-2}\cdot\text{sr}^{-1}
      \cdot\text{µm}^{-1}`.
   3. Les incertitudes relatives indépendantes s'ajoutent
      quadratiquement : :math:`\sqrt{2^2 + 0{,}5^2 + 0{,}5^2} \approx 2{,}1\,\%`.
      L'incertitude de la référence domine : la qualité d'une mesure
      absolue dépend avant tout de sa traçabilité.
