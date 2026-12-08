Chapitre 1 · LED, radiométrie et sources d'éclairage
====================================================

.. admonition:: Objectifs
   :class: objectives

   - Expliquer le principe de l'électroluminescence et le choix des
     matériaux d'une LED.
   - Utiliser correctement les grandeurs radiométriques et photométriques :
     flux, éclairement, intensité, luminance.
   - Calculer un angle solide et une étendue géométrique, et en déduire le
     flux collecté par un système optique.
   - Comparer les sources d'éclairage (efficacité lumineuse, indice de rendu
     des couleurs, durée de vie).

Diapositives du cours : `diapositives <../slides/led/index.html>`__.

.. note::

   Ce chapitre est adapté d'un contenu original de Raphaël Clerc.

Notions de base sur les LED
---------------------------

.. admonition:: Diode électroluminescente

   Une diode électroluminescente (DEL, ou LED) est une source de lumière à
   semi-conducteur. Lorsqu'elle est polarisée en direct, les électrons et les
   trous injectés se **recombinent** et libèrent leur énergie sous forme de
   photons : c'est l'**électroluminescence**. L'énergie des photons, donc la
   couleur, est fixée par la **bande interdite** :math:`E_g` du
   semi-conducteur :

   .. math::

      \lambda \approx \frac{hc}{E_g},
      \qquad
      \lambda~(\mu\mathrm{m}) \approx \frac{1{,}24}{E_g~(\mathrm{eV})}.

D'abord utilisées comme voyants, les LED servent aujourd'hui à l'éclairage
général, et couvrent l'ultraviolet, le visible et l'infrarouge.

Repères historiques
~~~~~~~~~~~~~~~~~~~

- **1907** : H. J. Round découvre l'électroluminescence dans un cristal de
  carbure de silicium.
- **1961** : J. R. Biard et G. Pittman (Texas Instruments) observent
  l'émission infrarouge de l'arséniure de gallium (GaAs).
- **1962** : N. Holonyak Jr. (General Electric) réalise la première LED
  visible (rouge).
- **1968** : Monsanto produit en série des LED rouges en GaAsP.
- **1994** : S. Nakamura (Nichia) présente la première LED bleue de forte
  luminosité, en InGaN. Le prix Nobel de physique 2014 récompense I. Akasaki,
  H. Amano et S. Nakamura pour l'invention des LED bleues efficaces, qui ont
  rendu possibles les sources blanches.

Matériaux
~~~~~~~~~

Une LED efficace demande :

- un semi-conducteur à **bande interdite directe**, dopable N et P, sur
  lequel on sait faire des contacts : ce sont les composés **III-V**
  (arséniures, phosphures, nitrures) ;
- une **faible densité de défauts**, qui provoquent des recombinaisons non
  radiatives ;
- un **substrat** de bonne qualité dont le paramètre de maille est adapté.

Les LED rouges utilisent des substrats massifs de GaAs, disponibles et de
bonne qualité. Faute de substrat natif, les alliages InGaN des LED bleues
sont épitaxiés sur saphir (désaccord de maille de 13,9 %), sur carbure de
silicium (3,4 %) ou, plus difficilement, sur silicium (16,9 %).

.. figure:: ../figures/oe_gap_lambda.png
   :width: 70%

   Longueur d'onde d'émission en fonction de la bande interdite,
   :math:`\lambda = hc/E_g`, avec quelques semi-conducteurs usuels.

Structure et boîtier
~~~~~~~~~~~~~~~~~~~~

Dans une simple jonction PN, les recombinaisons ont lieu dans une large
région où la concentration en porteurs minoritaires varie fortement. Les
**hétérostructures** (puits quantiques) confinent les porteurs dans une
couche mince et augmentent le rendement. Un luminaire à LED associe
ensuite la puce, un boîtier, une optique d'extraction, une gestion
thermique et une alimentation pilotée.

.. admonition:: Exercice 1.1

   Calculer la bande interdite nécessaire pour émettre à 450 nm (bleu) et à
   630 nm (rouge). Pourquoi le silicium, de bande interdite 1,12 eV et
   indirecte, ne convient-il pas pour faire des LED ?

Radiométrie
-----------

L'optique géométrique décrit la trajectoire des rayons ; la radiométrie
quantifie la **quantité de lumière** transportée. Elle répond à la question
de l'ingénieur : mon système optique recevra-t-il assez de lumière pour
fonctionner ? Elle repose sur les lois de l'optique géométrique et sur
l'aspect corpusculaire de la lumière, de l'ultraviolet à l'infrarouge
thermique.

Grandeurs énergétiques et visuelles
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

On exprime les grandeurs en **unités énergétiques** (watt) ou en **unités
visuelles** quand seule compte la partie visible du rayonnement (éclairage,
affichage, multimédia).

.. list-table::
   :header-rows: 1

   * - Grandeur
     - Symbole
     - Unité énergétique
     - Unité visuelle
   * - Énergie
     - :math:`Q`
     - J
     - lm·s
   * - Flux
     - :math:`F`
     - W
     - lumen (lm)
   * - Éclairement
     - :math:`E`
     - W·m\ :sup:`-2`
     - lux (lx = lm·m\ :sup:`-2`)
   * - Intensité
     - :math:`I`
     - W·sr\ :sup:`-1`
     - candela (cd)
   * - Luminance
     - :math:`L`
     - W·m\ :sup:`-2`·sr\ :sup:`-1`
     - cd·m\ :sup:`-2`

L'œil a deux régimes : la vision **photopique** (de jour, cônes), dont la
sensibilité :math:`V(\lambda)` culmine à 555 nm, et la vision
**scotopique** (de nuit, bâtonnets), dont la sensibilité :math:`V'(\lambda)`
culmine à 507 nm. Le spectre visible s'étend d'environ 380 à 720 nm.

.. admonition:: Flux visuel

   .. math::

      F_v = K_m\int F_{e,\lambda}(\lambda)\,V(\lambda)\,\mathrm{d}\lambda,
      \qquad K_m = 683~\mathrm{lm/W}

   (:math:`K'_m = 1700~\mathrm{lm/W}` en vision scotopique). Ce lien
   mêle physique et psychophysiologie : il dépend de l'observateur standard
   défini par la CIE.

Angle solide
~~~~~~~~~~~~

.. admonition:: Angle solide

   Un objet est vu depuis :math:`O` sous l'angle solide
   :math:`\Omega = \Sigma/r^2`, où :math:`\Sigma` est l'aire de sa
   projection sur une sphère de rayon :math:`r` (unité : stéradien, sr).
   Pour un petit élément de surface incliné de :math:`\theta`,
   :math:`\mathrm{d}\Omega = \mathrm{d}S\cos\theta/r^2` ; en coordonnées
   sphériques, :math:`\mathrm{d}^2\Omega = \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi`.

- espace entier : :math:`4\pi` sr ;
- cône de demi-angle au sommet :math:`\alpha` :
  :math:`\Omega = 2\pi(1 - \cos\alpha)` ;
- petit disque de rayon angulaire :math:`\alpha \ll 1` :
  :math:`\Omega \approx \pi\alpha^2`.

.. admonition:: Exercice 1.2

   Le Soleil a un diamètre angulaire de 0,52°. Calculer l'angle solide sous
   lequel on le voit depuis la Terre.

Étendue géométrique
~~~~~~~~~~~~~~~~~~~

L'angle solide d'un faisceau n'est pas conservé par réfraction : une lentille
le modifie. On cherche une grandeur qui caractérise complètement un pinceau
de lumière et qui se conserve lors de sa propagation.

.. admonition:: Étendue géométrique

   Pour un pinceau joignant deux éléments de surface :math:`\mathrm{d}S_1`
   et :math:`\mathrm{d}S_2`, distants de :math:`d_{12}`, inclinés de
   :math:`\theta_1` et :math:`\theta_2` sur l'axe, dans un milieu d'indice
   :math:`n` :

   .. math::

      \mathrm{d}^2G = n^2\,\frac{\mathrm{d}S_1\cos\theta_1\,\mathrm{d}S_2\cos\theta_2}{d_{12}^2}
      = n^2\,\mathrm{d}S_1\cos\theta_1\,\mathrm{d}\Omega_2
      = n^2\,\mathrm{d}\Omega_1\,\mathrm{d}S_2\cos\theta_2

   (unité : m²·sr).

Pour un faisceau non élémentaire, deux approximations suffisent le plus
souvent :

- **surfaces petites ou éloignées** :
  :math:`G \approx n^2\,S_1\cos\theta_1\,S_2\cos\theta_2/d^2` ;
- **surface** :math:`S_1` **petite face à une surface circulaire
  coaxiale** vue sous le demi-angle :math:`\theta_r` (une photodiode
  derrière une lentille, par exemple) :

  .. math::

     G = \pi n^2 S_1\sin^2\theta_r.

.. admonition:: Principe fondamental de la radiométrie

   Grâce aux lois de Snell-Descartes, on montre que
   :math:`n_1^2\cos\theta_1\,\mathrm{d}\Omega_1 = n_2^2\cos\theta_2\,\mathrm{d}\Omega_2` :
   l'**étendue se conserve** par réfraction et par réflexion.

   - Un système optique sans perte ne peut **jamais diminuer** l'étendue
     d'un faisceau : il échange surface contre divergence.
   - On ne réduit l'étendue qu'en réduisant le flux (diaphragme).
   - La plus petite étendue de la chaîne source–optique–détecteur limite
     les performances radiométriques.
   - La diffusion (surface rugueuse, brouillard) augmente toujours
     l'étendue. C'est parfois recherché : les optiques d'éclairage diffusent
     pour obtenir un faisceau large et homogène.

L'étendue joue en optique le rôle de l'entropie en thermodynamique.

.. admonition:: Exercice 1.3

   1. Calculer l'étendue d'une photodiode carrée de 100 µm de côté placée
      au foyer d'une lentille de 4 cm de diamètre et de 10 cm de focale.
   2. Un filament halogène d'environ 10 mm² rayonne dans :math:`4\pi` sr.
      Une fibre monomode a un cœur d'environ 10 µm² et une ouverture
      numérique de 0,2. Quelle fraction du flux de la lampe peut-on, au
      mieux, injecter dans la fibre ?

Flux, éclairement, intensité, luminance
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Flux

   Le **flux énergétique** :math:`F_e` est une énergie par unité de temps
   (W). Pour un rayonnement monochromatique, le **flux photonique** est
   :math:`F_{ph} = F_e\,\lambda/(hc)` (photons/s). Le flux ne dit rien de la
   géométrie de la source ni de la répartition angulaire.

.. admonition:: Éclairement

   L'**éclairement** est le flux reçu par unité de surface :
   :math:`E = \mathrm{d}F/\mathrm{d}S` (W·m\ :sup:`-2` ou lux). Pour une
   source, on parle d'**émittance** (flux émis par unité de surface).

Quelques éclairements typiques : moins de 0,01 lx par nuit noire, 200 à
400 lx dans un appartement bien éclairé, 500 à 25 000 lx dehors par ciel
couvert, 50 000 à 100 000 lx en plein soleil.

.. admonition:: Intensité

   L'**intensité** est le flux émis par unité d'angle solide dans une
   direction donnée :
   :math:`I(\theta, \varphi) = \mathrm{d}F/\mathrm{d}\Omega` (W·sr\ :sup:`-1`
   ou candela). Sa variation avec la direction est l'**indicatrice** (ou
   diagramme de rayonnement). Elle convient aux sources quasi ponctuelles
   (LED, lasers) mais ne renseigne pas sur la taille de la source.

La **candela** est une unité de base du SI : c'est l'intensité d'une source
monochromatique de fréquence :math:`540\times10^{12}` Hz dont l'intensité
énergétique vaut 1/683 W·sr\ :sup:`-1`. Attention : en physique, le mot
« intensité » désigne souvent une puissance, voire un éclairement.

.. admonition:: Luminance

   La **luminance** d'un élément de source :math:`\mathrm{d}S`, dans la
   direction :math:`(\theta, \varphi)`, est

   .. math::

      L = \frac{\mathrm{d}I}{\mathrm{d}S\cos\theta}
        = \frac{\mathrm{d}^2F}{\mathrm{d}S\cos\theta\,\mathrm{d}\Omega}
        = n^2\,\frac{\mathrm{d}^2F}{\mathrm{d}^2G}

   (W·m\ :sup:`-2`·sr\ :sup:`-1` ou cd·m\ :sup:`-2`).

La conservation de l'étendue entraîne la **conservation de la luminance**
(au facteur :math:`n^2` près) en l'absence d'absorption et de diffusion : la
luminance de l'image d'une source est au plus égale à celle de la source.
Avec une transmission :math:`T < 1`, :math:`L_{\text{image}} = T\,L_{\text{source}}`.

.. admonition:: Source lambertienne

   Une source **lambertienne** a la même **luminance** dans toutes les
   directions (surfaces mates ou rugueuses). Son intensité varie en
   :math:`\cos\theta` et :math:`F = \pi L S`. À ne pas confondre avec une
   source isotrope, dont l'**intensité** est la même dans toutes les
   directions.

.. admonition:: Relations radiométriques

   - :math:`n^2\,\mathrm{d}^2F = L\,\mathrm{d}^2G` et
     :math:`\mathrm{d}F = I\,\mathrm{d}\Omega` ;
   - faisceau circulaire de luminance uniforme :
     :math:`F = \pi n^2 L S\sin^2\theta` ;
   - faisceau circulaire d'intensité uniforme :
     :math:`F = 2\pi I(1 - \cos\theta)` ;
   - source d'intensité :math:`I` éclairant une surface à la distance
     :math:`d` sous l'incidence :math:`\theta` (loi de Bouguer) :
     :math:`E = I\cos\theta/d^2`.

   Pour un objet en 3D, la surface à prendre en compte pour le flux reçu est
   sa section transversale (:math:`\pi R^2` pour une sphère).

.. admonition:: Exercice 1.4

   La luminance du Soleil vaut environ
   :math:`2{,}2\times10^7` W·m\ :sup:`-2`·sr\ :sup:`-1` et son diamètre
   angulaire 0,5°. Calculer l'éclairement solaire au sommet de
   l'atmosphère.

Sources d'éclairage
-------------------

Sources conventionnelles
~~~~~~~~~~~~~~~~~~~~~~~~

- **Lampes à incandescence et halogènes** : un filament chauffé rayonne
  comme un corps noir. Peu coûteuses et sans électronique, elles sont peu
  efficaces (environ 16 lm/W) et durent environ 1000 h. Dans une lampe
  halogène, un cycle chimique redépose le tungstène évaporé sur le filament.
  L'Union européenne a progressivement interdit les lampes à incandescence
  (2009-2012), puis la plupart des halogènes (2018).
- **Lampes à décharge** : un arc électrique traverse un gaz. Plus
  efficaces, elles sont plus complexes, demandent un ballast et ont parfois
  un temps de démarrage. On distingue les lampes **basse pression**
  (fluorescentes, néon, sodium basse pression, jusqu'à 200 lm/W mais
  monochromatique) et **haute pression** (sodium haute pression,
  halogénures métalliques, 75 à 100 lm/W).
- **Lampes fluorescentes** : la décharge dans la vapeur de mercure émet de
  l'UV, converti en visible par une poudre fluorescente. Environ 60 lm/W
  pour une fluocompacte, IRC d'environ 80, mais elles contiennent du
  mercure.

LED blanches
~~~~~~~~~~~~

Deux approches permettent d'obtenir de la lumière blanche :

- **mélange RVB** : trois puces (rouge, vert, bleu) pilotées
  indépendamment. Cette approche offre de la souplesse et, en principe, un
  meilleur rendement, mais demande une boucle de rétroaction pour rester
  stable en température et dans le temps. Les LED vertes restent la
  principale limite (*green gap*) ;
- **LED bleue et luminophore** : un luminophore jaune (grenat d'yttrium et
  d'aluminium dopé cérium, YAG:Ce³⁺) convertit une partie du bleu. C'est la
  solution la plus répandue. Les LED blanc froid sont plus efficaces ; les
  LED blanc chaud, à plusieurs luminophores, ont un meilleur rendu des
  couleurs.

Critères de comparaison
~~~~~~~~~~~~~~~~~~~~~~~

- **Efficacité lumineuse** (lm/W) : la quantité de lumière produite par
  watt électrique consommé.
- **Indice de rendu des couleurs** (IRC, de 0 à 100) : l'aptitude d'une
  source à restituer les couleurs d'un objet par rapport à une source de
  référence. On compare huit échantillons de couleur standard de la CIE sous
  les deux sources, et l'on retranche les écarts moyens à 100. Ses limites
  pour les LED ont conduit la CIE à proposer un indice de fidélité des
  couleurs (2017).
- **Autres critères** : durée de vie, prix, flux total, temps d'allumage,
  tenue aux cycles marche/arrêt, résistance aux chocs, stabilité en
  température et en tension, vieillissement, sécurité.

.. list-table:: Avantages et inconvénients des LED pour l'éclairage
   :header-rows: 1

   * - Avantages
     - Inconvénients
   * - efficacité élevée ; petite taille ; allumage en quelques
       microsecondes ; tenue aux cycles ; peu d'infrarouge émis ; durée de
       vie de 35 000 à 50 000 h ; résistance aux chocs ; faisceau
       focalisable
     - coût initial ; forte dépendance à la température (dissipateur
       nécessaire) ; spectre éloigné de celui d'un corps noir ; risque lié à
       la lumière bleue ; éblouissement (forte luminance) ; scintillement
       selon la qualité du convertisseur ; perturbation des rythmes
       circadiens

Perspectives
~~~~~~~~~~~~

La **loi de Haitz** prévoit que, tous les dix ans, le flux d'une LED est
multiplié par 20 au moins et le coût par lumen divisé par 10 au moins.
L'efficacité maximale théorique d'une LED blanche est d'environ 260 lm/W ;
aux forts courants, la gestion thermique et la dégradation de l'encapsulant
limitent les performances. Les LED ouvrent aussi d'autres marchés :
automobile, affichage (micro-LED), communication par la lumière (Li-Fi).

.. admonition:: À retenir

   - La couleur d'une LED est fixée par la bande interdite :
     :math:`\lambda~(\mu\mathrm{m}) \approx 1{,}24/E_g~(\mathrm{eV})`.
   - Flux (W, lm), éclairement (W·m\ :sup:`-2`, lx), intensité
     (W·sr\ :sup:`-1`, cd), luminance (W·m\ :sup:`-2`·sr\ :sup:`-1`,
     cd·m\ :sup:`-2`).
   - L'étendue géométrique et la luminance se conservent dans un système
     sans perte : on ne concentre pas la lumière sans perdre de flux.
