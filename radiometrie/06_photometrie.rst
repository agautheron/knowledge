6 · Photométrie
===============

.. admonition:: Objectifs
   :class: objectives

   - Comprendre le lien entre grandeurs radiométriques et photométriques.
   - Connaître les courbes de sensibilité de l'œil :math:`V(\lambda)` et
     :math:`V'(\lambda)`.
   - Manipuler le lumen, la candela, le lux et le :math:`\text{cd}\cdot\text{m}^{-2}`.
   - Calculer l'efficacité lumineuse d'un rayonnement et d'une source.

Du watt au lumen
----------------

La **photométrie** mesure le rayonnement tel que le perçoit l'œil humain.
Un watt de rayonnement infrarouge ou ultraviolet n'éclaire rien ; un watt
de lumière verte paraît beaucoup plus lumineux qu'un watt de lumière
rouge ou bleue. Chaque grandeur radiométrique a donc un équivalent
photométrique, obtenu en **pondérant le spectre par la sensibilité de
l'œil**.

.. figure:: figures/rad_vlambda.png
   :width: 70%
   :align: center

   Efficacité lumineuse relative de l'œil normalisée par la CIE, en vision
   de jour (photopique, :math:`V(\lambda)`, maximum à 555 nm) et en vision
   de nuit (scotopique, :math:`V'(\lambda)`, maximum à 507 nm). Les
   courbes tracées sont des approximations analytiques des tables de la
   CIE.

- En **vision photopique** (luminances supérieures à quelques
  :math:`\text{cd}\cdot\text{m}^{-2}`), ce sont les cônes qui travaillent ; leur
  sensibilité est maximale vers 555 nm, dans le vert-jaune.
- En **vision scotopique** (nuit), seuls les bâtonnets sont actifs ; la
  sensibilité se décale vers le bleu (507 nm) : c'est l'**effet
  Purkinje**, qui fait paraître les rouges plus sombres et les bleus plus
  clairs au crépuscule.

Pour une grandeur spectrale :math:`X_\lambda` (flux, luminance,
éclairement...), la grandeur photométrique correspondante s'écrit, en
vision photopique :

.. math::

   X_v = K_m\int_{360\ \text{nm}}^{830\ \text{nm}} V(\lambda)\,X_\lambda\,
   \mathrm{d}\lambda, \qquad K_m = 683\ \text{lm/W}.

L'indice :math:`v` (*visual*) distingue les grandeurs photométriques. La
constante :math:`K_m` vient de la définition de la candela, unité de base
du Système international : une source monochromatique de fréquence
:math:`540 \times 10^{12}` Hz (555 nm) d'intensité :math:`1/683\
\text{W}\cdot\text{sr}^{-1}` a une intensité lumineuse de 1 candela.

Les unités photométriques
-------------------------

Toutes les relations géométriques des chapitres 1 à 3 restent valables :
seules les unités changent.

.. list-table::
   :header-rows: 1
   :widths: 25 25 25 25

   * - Radiométrie
     - Unité
     - Photométrie
     - Unité
   * - Flux :math:`\Phi`
     - W
     - Flux lumineux :math:`\Phi_v`
     - lumen (lm)
   * - Intensité :math:`I`
     - :math:`\text{W}\cdot\text{sr}^{-1}`
     - Intensité lumineuse :math:`I_v`
     - candela (cd = lm/sr)
   * - Éclairement :math:`E`
     - :math:`\text{W}\cdot\text{m}^{-2}`
     - Éclairement lumineux :math:`E_v`
     - lux (lx = :math:`\text{lm}\cdot\text{m}^{-2}`)
   * - Exitance :math:`M`
     - :math:`\text{W}\cdot\text{m}^{-2}`
     - Exitance lumineuse :math:`M_v`
     - :math:`\text{lm}\cdot\text{m}^{-2}`
   * - Luminance :math:`L`
     - :math:`\text{W}\cdot\text{m}^{-2}\cdot\text{sr}^{-1}`
     - Luminance lumineuse :math:`L_v`
     - :math:`\text{cd}\cdot\text{m}^{-2}` (nit)

.. note::

   Quelques ordres de grandeur d'éclairement lumineux : nuit sans lune
   :math:`10^{-3}` lx, pleine lune 0,2 lx, bureau 500 lx, ciel couvert
   10 000 lx, plein soleil 100 000 lx. L'œil couvre ainsi plus de dix
   ordres de grandeur, grâce à la pupille, à l'adaptation chimique de la
   rétine et au passage des cônes aux bâtonnets.

Et quelques luminances : écran d'ordinateur 100 à 500
:math:`\text{cd}\cdot\text{m}^{-2}`, ciel bleu environ 5000 :math:`\text{cd}\cdot\text{m}^{-2}`,
filament d'une lampe à incandescence :math:`10^7` :math:`\text{cd}\cdot\text{m}^{-2}`,
Soleil :math:`1{,}6 \times 10^9` :math:`\text{cd}\cdot\text{m}^{-2}`.

Efficacité lumineuse
--------------------

Deux notions, souvent confondues, mesurent l'efficacité d'une source
d'éclairage.

L'**efficacité lumineuse du rayonnement** (*LER*, *luminous efficacy of
radiation*) indique combien de lumens contient un watt **optique** :

.. math::

   K = \frac{\Phi_v}{\Phi} = \frac{K_m\int V(\lambda)\,\Phi_\lambda\,
   \mathrm{d}\lambda}{\int \Phi_\lambda\,\mathrm{d}\lambda}
   \qquad (\text{lm/W}).

Elle ne dépend que de la forme du spectre ; elle vaut au maximum 683 lm/W,
pour une source monochromatique à 555 nm (qui serait verte, donc impropre à
l'éclairage).

.. figure:: figures/rad_efficacite.png
   :width: 70%
   :align: center

   Efficacité lumineuse du rayonnement d'un corps noir en fonction de sa
   température. Elle est maximale (environ 96 lm/W) vers 6600 K. Une lampe
   à incandescence (illuminant A, 2856 K) n'en atteint qu'une quinzaine.

L'**efficacité lumineuse d'une source** (*luminous efficacy of a source*)
indique combien de lumens elle produit par watt **électrique** consommé :

.. math::

   \eta_v = \frac{\Phi_v}{P_{\text{élec}}} = K\,\eta_e,

où :math:`\eta_e = \Phi/P_{\text{élec}}` est le rendement de conversion
électrique-optique. C'est le chiffre indiqué sur les emballages des
lampes : environ 15 lm/W pour une lampe à incandescence, 60 à 100 lm/W pour
une lampe fluorescente, 100 à 200 lm/W pour une LED blanche.

Exercices
---------

Exercice 6.1 · Laser vert, laser rouge
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Deux pointeurs laser émettent chacun 5 mW, l'un à 532 nm
(:math:`V = 0{,}88`), l'autre à 650 nm (:math:`V = 0{,}11`).

1. Calculer le flux lumineux de chacun.
2. Lequel paraît le plus lumineux ? Dans quel rapport ?
3. Les deux lasers sont-ils aussi dangereux pour la rétine ?

.. solution::

   1. Vert : :math:`683 \times 0{,}88 \times 0{,}005 = 3{,}0` lm. Rouge :
      :math:`683 \times 0{,}11 \times 0{,}005 = 0{,}37` lm.
   2. Le vert paraît environ 8 fois plus lumineux, à puissance égale.
   3. Oui, à peu près : le danger dépend de la puissance optique déposée
      sur la rétine (en watts), pas de la sensation lumineuse. Les normes
      de sécurité laser sont exprimées en grandeurs radiométriques.

Exercice 6.2 · Éclairer un bureau
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Une ampoule LED émet 800 lm de façon à peu près isotrope. Elle est placée à
1,5 m au-dessus d'un bureau.

1. Calculer son intensité lumineuse et l'éclairement lumineux qu'elle
   produit sur le bureau, à sa verticale.
2. La norme recommande 500 lx pour un poste de travail. Combien d'ampoules
   faudrait-il ? Quelle solution est plus raisonnable ?
3. Une feuille de papier (:math:`\rho = 0{,}8`, lambertienne) est éclairée
   par 500 lx. Calculer sa luminance lumineuse et la comparer à celle d'un
   écran.

.. solution::

   1. :math:`I_v = 800/(4\pi) = 64` cd et :math:`E_v = I_v/h^2 = 64/2{,}25 =
      28` lx.
   2. Il en faudrait 18 : on préfère rapprocher la source (une lampe de
      bureau à 40 cm, avec un réflecteur qui concentre le flux vers le bas).
   3. :math:`L_v = \rho E_v/\pi = 0{,}8 \times 500/\pi = 127\
      \text{cd}\cdot\text{m}^{-2}`, du même ordre qu'un écran réglé confortablement :
      c'est ce qui limite la fatigue visuelle.

Exercice 6.3 · Rendement d'une LED
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Une LED blanche consomme 6,7 W et produit 1000 lm. Son spectre a une
efficacité lumineuse :math:`K = 300` lm/W.

1. Calculer son efficacité lumineuse :math:`\eta_v`.
2. Calculer la puissance optique émise et le rendement de conversion
   :math:`\eta_e`. Où passe le reste de la puissance ?

.. solution::

   1. :math:`\eta_v = 1000/6{,}7 = 150` lm/W.
   2. :math:`\Phi = \Phi_v/K = 1000/300 = 3{,}3` W, donc :math:`\eta_e =
      3{,}3/6{,}7 = 50\,\%`. Le reste est dissipé en chaleur dans la puce et
      le luminophore : c'est pourquoi les LED de puissance ont besoin d'un
      radiateur.
