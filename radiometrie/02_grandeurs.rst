2 · Les grandeurs radiométriques
================================

.. admonition:: Objectifs
   :class: objectives

   - Définir le flux, l'exitance, l'éclairement, l'intensité et la
     luminance, et savoir laquelle utiliser selon la situation.
   - Comprendre pourquoi la luminance est la grandeur fondamentale.
   - Passer d'une grandeur à l'autre par intégration.
   - Utiliser les grandeurs spectrales et les grandeurs photoniques.

Le flux : une puissance
-----------------------

La grandeur de base est le **flux** (ou flux énergétique, puissance
rayonnante) :

.. math::

   \Phi = \frac{\mathrm{d}Q}{\mathrm{d}t} \qquad \text{(W)},

où :math:`Q` est l'énergie rayonnante transportée. Le flux répond à la
question « combien de puissance ? », mais ne dit rien de la manière dont
elle se répartit **dans l'espace** (sur une surface) ni **dans les
directions** (dans un angle solide). Les quatre autres grandeurs sont des
**densités** de flux, par unité de surface, d'angle solide, ou des deux.

.. figure:: figures/rad_grandeurs.png
   :width: 100%
   :align: center

   Les quatre densités de flux. De gauche à droite : l'exitance (flux
   **émis** par unité de surface, dans toutes les directions),
   l'éclairement (flux **reçu** par unité de surface, de toutes les
   directions), l'intensité (flux émis par une source ponctuelle par unité
   d'angle solide) et la luminance (flux par unité de surface projetée et
   par unité d'angle solide).

Densités surfaciques : exitance et éclairement
----------------------------------------------

Une surface élémentaire :math:`\mathrm{d}S` peut émettre ou recevoir le
flux :math:`\mathrm{d}\Phi`, toutes directions confondues (un hémisphère).

- L'**exitance** caractérise une source : :math:`M = \mathrm{d}\Phi/
  \mathrm{d}S`, en :math:`\text{W}\cdot\text{m}^{-2}`.
- L'**éclairement** (ou irradiance) caractérise un récepteur :
  :math:`E = \mathrm{d}\Phi/\mathrm{d}S`, en :math:`\text{W}\cdot\text{m}^{-2}`.

Les deux ont la même unité et la même définition ; seul le sens du flux
diffère. L'éclairement solaire au sol, par beau temps et Soleil au zénith,
est d'environ :math:`1000\ \text{W}\cdot\text{m}^{-2}`.

Densité angulaire : l'intensité
-------------------------------

Pour une source **ponctuelle** (petite devant la distance d'observation),
on ne peut pas définir de densité surfacique, mais on peut dire comment le
flux se répartit selon les directions. L'**intensité** est le flux émis par
unité d'angle solide dans une direction donnée :

.. math::

   I = \frac{\mathrm{d}\Phi}{\mathrm{d}\Omega} \qquad (\text{W}\cdot\text{sr}^{-1}).

Une source **isotrope** a la même intensité dans toutes les directions :
:math:`\Phi = 4\pi I`. La notion d'intensité n'a de sens que loin de la
source : de près, une ampoule n'est plus ponctuelle.

.. warning::

   En optique ondulatoire, on appelle souvent « intensité » la grandeur
   :math:`|E|^2`, qui est en fait un éclairement (en
   :math:`\text{W}\cdot\text{m}^{-2}`). En radiométrie, l'intensité est toujours une
   puissance **par stéradian**.

La luminance, grandeur fondamentale
-----------------------------------

Pour une source **étendue**, il faut décrire à la fois d'où part le flux
(position sur la surface) et dans quelle direction il part. On définit la
**luminance** :

.. math::

   L = \frac{\mathrm{d}^2\Phi}{\mathrm{d}S\cos\theta\,\mathrm{d}\Omega}
   \qquad (\text{W}\cdot\text{m}^{-2}\cdot\text{sr}^{-1}).

.. figure:: figures/rad_luminance.png
   :width: 65%
   :align: center

   Définition de la luminance. Le flux :math:`\mathrm{d}^2\Phi` quitte
   l'élément :math:`\mathrm{d}S` dans le petit cône :math:`\mathrm{d}\Omega`
   autour de la direction :math:`\theta`. Vu de cette direction, l'élément
   n'a que l'aire **apparente** :math:`\mathrm{d}S\cos\theta` (en vert).

Le facteur :math:`\cos\theta` est essentiel : la luminance est rapportée à
l'aire **apparente**, celle que voit un observateur placé dans la direction
:math:`\theta`. Ce choix a deux conséquences remarquables :

- la luminance est ce que « voit » un œil ou une caméra : deux surfaces de
  même luminance paraissent également brillantes, quelle que soit leur
  distance (chapitre 3) ;
- la luminance d'une source idéalement diffusante (lambertienne) ne dépend
  pas de la direction d'observation (chapitre 4).

On retrouve toutes les autres grandeurs en intégrant la luminance :

.. math::

   M = \int_{2\pi} L\cos\theta\,\mathrm{d}\Omega, \qquad
   E = \int_{2\pi} L_{\text{inc}}\cos\theta\,\mathrm{d}\Omega, \qquad
   I = \int_S L\cos\theta\,\mathrm{d}S.

Avec l'étendue :math:`\mathrm{d}^2G = \mathrm{d}S\cos\theta\,\mathrm{d}\Omega`
du chapitre 1, la définition se lit simplement :

.. math::

   \boxed{\mathrm{d}^2\Phi = L\,\mathrm{d}^2G}

**Le flux est le produit de la luminance par l'étendue.** C'est la relation
la plus importante du cours : la luminance décrit la source, l'étendue
décrit la géométrie de l'instrument.

.. important::

   Pour choisir la bonne grandeur :

   - source ponctuelle, on s'intéresse aux directions : **intensité** ;
   - source étendue, flux total émis par unité de surface : **exitance** ;
   - récepteur, flux reçu par unité de surface : **éclairement** ;
   - tout le reste, et en particulier tout ce qui traverse un instrument
     d'optique : **luminance**.

Grandeurs spectrales
--------------------

Le rayonnement réel est polychromatique. Chaque grandeur :math:`X` a une
version **spectrale**, qui est sa densité par unité de longueur d'onde :

.. math::

   X_\lambda = \frac{\mathrm{d}X}{\mathrm{d}\lambda}, \qquad
   X = \int_0^\infty X_\lambda\,\mathrm{d}\lambda.

Par exemple, la luminance spectrale :math:`L_\lambda` s'exprime en
:math:`\text{W}\cdot\text{m}^{-2}\cdot\text{sr}^{-1}\cdot\text{m}^{-1}`, et plus souvent, en
pratique, par nanomètre ou par micromètre.

.. figure:: figures/rad_spectral.png
   :width: 70%
   :align: center

   Luminance spectrale d'un corps noir à 3000 K. Une bande étroite
   :math:`\mathrm{d}\lambda` contient la luminance
   :math:`L_\lambda\,\mathrm{d}\lambda` (barre bleue) ; la luminance dans
   la bande visible est l'aire sous la courbe entre 400 et 700 nm (zone
   orange).

.. warning::

   On peut aussi écrire les densités par unité de fréquence
   (:math:`X_\nu`) ou de nombre d'onde (:math:`X_\sigma`). Comme
   :math:`\nu = c/\lambda`, l'égalité :math:`X_\nu\,|\mathrm{d}\nu| =
   X_\lambda\,|\mathrm{d}\lambda|` donne :math:`X_\nu = X_\lambda\,
   \lambda^2/c`. Les deux courbes n'ont **pas** leur maximum au même
   endroit : le maximum d'un spectre dépend de la variable choisie.

Grandeurs photoniques
---------------------

Les détecteurs quantiques (photodiodes, capteurs CCD et CMOS) comptent des
photons, pas des joules. Un photon de longueur d'onde :math:`\lambda`
transporte l'énergie :math:`hc/\lambda`, donc un flux spectral
:math:`\Phi_\lambda` correspond au flux de photons

.. math::

   \Phi_{p,\lambda} = \frac{\lambda}{hc}\,\Phi_\lambda
   \qquad (\text{photons}\cdot\text{s}^{-1}\cdot\text{m}^{-1}).

Toutes les grandeurs ont ainsi un équivalent photonique (luminance
photonique en :math:`\text{photons}\cdot\text{s}^{-1}\cdot\text{m}^{-2}\cdot\text{sr}^{-1}`,
etc.), qu'on note avec l'indice :math:`p` (ou :math:`q`). À puissance
égale, un faisceau infrarouge contient plus de photons qu'un faisceau
bleu.

Synthèse
--------

.. list-table::
   :header-rows: 1
   :widths: 20 12 25 43

   * - Grandeur
     - Symbole
     - Unité
     - Usage
   * - Flux
     - :math:`\Phi`
     - W
     - puissance totale d'une source, reçue par un détecteur
   * - Exitance
     - :math:`M`
     - :math:`\text{W}\cdot\text{m}^{-2}`
     - émission d'une surface (corps noir)
   * - Éclairement
     - :math:`E`
     - :math:`\text{W}\cdot\text{m}^{-2}`
     - réception sur une surface (capteur, plan image)
   * - Intensité
     - :math:`I`
     - :math:`\text{W}\cdot\text{sr}^{-1}`
     - source ponctuelle, diagramme d'émission
   * - Luminance
     - :math:`L`
     - :math:`\text{W}\cdot\text{m}^{-2}\cdot\text{sr}^{-1}`
     - source étendue, propagation, imagerie

Exercices
---------

Exercice 2.1 · Pointeur laser et Soleil
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Un pointeur laser émet 1 mW dans un faisceau de 1 mm de diamètre et de
divergence (demi-angle) 0,5 mrad. On assimile le faisceau à un cône issu
d'une surface de 1 mm de diamètre.

1. Calculer son intensité.
2. Calculer sa luminance.
3. Comparer avec la luminance du Soleil,
   :math:`L_\odot \approx 2 \times 10^{7}\ \text{W}\cdot\text{m}^{-2}\cdot\text{sr}^{-1}`.
   Pourquoi ne faut-il jamais regarder un laser, même de faible
   puissance ?

.. solution::

   1. :math:`\Omega = \pi\theta^2 = \pi (0{,}5 \times 10^{-3})^2 = 7{,}9
      \times 10^{-7}` sr, d'où :math:`I = \Phi/\Omega = 1{,}3 \times 10^{3}\
      \text{W}\cdot\text{sr}^{-1}`.
   2. :math:`S = \pi (0{,}5 \times 10^{-3})^2 = 7{,}9 \times 10^{-7}\
      \text{m}^2` et :math:`L = \Phi/(S\,\Omega) = 1{,}6 \times 10^{9}\
      \text{W}\cdot\text{m}^{-2}\cdot\text{sr}^{-1}`.
   3. Le laser est environ 80 fois plus lumineux que le Soleil. L'œil forme
      sur la rétine une image dont l'éclairement est proportionnel à la
      **luminance** de la source (chapitre 3) : un milliwatt de laser,
      concentré dans une très petite étendue, produit sur la rétine un
      éclairement bien supérieur à celui du Soleil.

Exercice 2.2 · Passer d'une grandeur à l'autre
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Une source plane de 1 cm² émet un flux total de 10 mW dans le demi-espace,
avec une luminance :math:`L` indépendante de la direction.

1. Calculer son exitance.
2. Exprimer :math:`M` en fonction de :math:`L` en intégrant sur
   l'hémisphère, et en déduire :math:`L`.
3. Calculer l'intensité :math:`I(\theta)` de la source, vue de loin.
   Vérifier qu'en intégrant :math:`I(\theta)` sur l'hémisphère on retrouve
   le flux total.

.. solution::

   1. :math:`M = \Phi/S = 10^{-2}/10^{-4} = 100\ \text{W}\cdot\text{m}^{-2}`.
   2. :math:`M = \int_{2\pi} L\cos\theta\,\mathrm{d}\Omega = L\,\Omega_p =
      \pi L` (angle solide projeté de l'hémisphère), donc :math:`L = M/\pi
      = 31{,}8\ \text{W}\cdot\text{m}^{-2}\cdot\text{sr}^{-1}`.
   3. :math:`I(\theta) = \int_S L\cos\theta\,\mathrm{d}S = L S\cos\theta =
      I_0\cos\theta` avec :math:`I_0 = 3{,}18 \times 10^{-3}\
      \text{W}\cdot\text{sr}^{-1}`. Alors :math:`\int I_0\cos\theta\,\mathrm{d}\Omega
      = \pi I_0 = 10` mW.

Exercice 2.3 · Combien de photons ?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Combien de photons par seconde émet un laser He-Ne de 1 mW
   (:math:`\lambda = 633` nm) ?
2. Même question pour un laser de 1 mW à 1550 nm. Commenter.

.. solution::

   1. :math:`hc/\lambda = 3{,}14 \times 10^{-19}` J, donc
      :math:`\Phi_p = 10^{-3}/3{,}14 \times 10^{-19} = 3{,}2 \times
      10^{15}` photons/s.
   2. Le nombre de photons est proportionnel à :math:`\lambda` :
      :math:`3{,}2 \times 10^{15} \times 1550/633 = 7{,}8 \times 10^{15}`
      photons/s. À puissance égale, un détecteur quantique de rendement
      donné délivre plus de courant dans l'infrarouge (chapitre 7).
