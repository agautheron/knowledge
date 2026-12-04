Chapitre IV · Les lasers
========================

.. admonition:: Objectifs
   :class: objectives

   - Décrire l'absorption, l'émission spontanée et l'émission stimulée, et
     expliquer la nécessité d'une inversion de population.
   - Comparer les systèmes à 3 et 4 niveaux.
   - Expliquer le rôle de la cavité : sélection spatiale (faisceau
     gaussien) et spectrale (modes longitudinaux), condition d'oscillation.
   - Expliquer le principe des lasers déclenchés et à modes verrouillés et
     estimer leur puissance crête.
   - Citer les principaux types de lasers et leurs applications médicales.

Le mot LASER signifie *Light Amplification by Stimulated Emission of
Radiation*. Un laser associe trois éléments : un **milieu amplificateur**,
un système de **pompage** et une **cavité** optique. Le premier laser (à
rubis) a été réalisé par Maiman en 1960.

Principe
--------

Le milieu amplificateur : l'émission stimulée
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Considérons deux niveaux d'énergie :math:`E_1 < E_2`, de populations
:math:`N_1` et :math:`N_2`, et un photon d'énergie
:math:`h\nu = E_2 - E_1`. Trois processus sont en compétition :

- **absorption** : un atome du niveau bas absorbe le photon et passe dans le
  niveau haut ;
- **émission spontanée** : un atome du niveau haut se désexcite en émettant
  un photon de direction et de phase aléatoires ;
- **émission stimulée** : un photon incident provoque la désexcitation d'un
  atome du niveau haut, qui émet un photon **identique** (même fréquence,
  même direction, même phase, même polarisation). La lumière est
  **amplifiée**.

Un photon a autant de chances d'être absorbé par un atome du niveau bas que
d'être dupliqué par un atome du niveau haut : absorption et émission
stimulée sont réciproques. Pour amplifier, il faut donc plus d'atomes dans
le niveau haut que dans le niveau bas. De plus, l'émission stimulée est
d'autant plus probable que le milieu contient beaucoup de photons
semblables, alors que l'émission spontanée tend à vider le niveau haut.

L'inversion de population
~~~~~~~~~~~~~~~~~~~~~~~~~

À l'équilibre thermodynamique, les populations suivent la loi de
Boltzmann :

.. math::

   N_2 = N_1\, e^{-(E_2 - E_1)/kT} < N_1.

Il faut donc créer une situation hors équilibre en apportant de l'énergie :
c'est le **pompage**, optique (absorption de photons, lampe flash, diode)
ou électrique (collisions dans une décharge, injection de courant). Il y a
amplification si l'**inversion de population** :math:`\Delta N = N_2 - N_1`
est positive.

La cavité optique
~~~~~~~~~~~~~~~~~

Le milieu amplificateur est placé entre deux miroirs, dont l'un est
partiellement transparent. La cavité **recycle les photons** : à chaque
aller-retour, l'émission stimulée les multiplie (effet de cascade), et une
partie sort par le miroir de sortie pour former le faisceau. La cavité est
aussi un **filtre spatial** : seuls les rayons très proches de l'axe
restent dans la cavité après de nombreux allers-retours.

En résumé : (1) atomes dans le niveau fondamental ; (2) pompage, qui porte
une majorité d'atomes dans le niveau excité ; (3) émissions spontanée puis
stimulée ; (4) effet de cascade dû à la cavité ; (5) émission à travers le
miroir de sortie.

Systèmes spectroscopiques
-------------------------

Tous les atomes ne permettent pas un effet laser. Il faut des transitions
purement radiatives et un ensemble de niveaux bien placés. Avec un pompage
optique, il faut au minimum **trois niveaux**.

- **Système à 3 niveaux** (rubis) : pompage :math:`E_1 \to E_3`,
  désexcitation rapide non radiative :math:`E_3 \to E_2`, émission laser
  :math:`E_2 \to E_1`. Le niveau :math:`E_2` doit être métastable (longue
  durée de vie) pour y stocker les atomes. Le niveau bas étant le
  fondamental, il faut porter plus de la moitié des atomes dans
  :math:`E_2` : le seuil est élevé.
- **Système à 4 niveaux** (Nd:YAG) : pompage :math:`E_0 \to E_3`, transition
  laser :math:`E_2 \to E_1`. Le niveau :math:`E_1` est assez loin du
  fondamental pour être quasi vide à l'équilibre, et se vide rapidement
  vers :math:`E_0`. L'inversion est obtenue dès qu'un atome atteint
  :math:`E_2` : le seuil est beaucoup plus bas.

.. figure:: ../figures/dmo_niveaux.png
   :width: 80%

   Systèmes à 3 niveaux (gauche) et à 4 niveaux (droite) : pompage (bleu),
   désexcitations non radiatives rapides (tirets) et transition laser
   (orange).

Propriétés des lasers
---------------------

Qualité spatiale : le faisceau gaussien
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

En régime stationnaire, l'onde qui oscille dans la cavité garde la même
structure spatiale à chaque aller-retour : c'est en général un **faisceau
gaussien**, dont le profil d'intensité est
:math:`I(r) \propto e^{-2r^2/w^2}`. Son rayon :math:`w(z)` est minimal
(:math:`w_0`) au **col** (*waist*) :

.. math::

   w^2(z) = w_0^2\left[1 + \left(\frac{z}{z_R}\right)^2\right], \qquad
   z_R = \frac{\pi w_0^2}{\lambda}, \qquad
   \theta = \frac{\lambda}{\pi w_0}.

.. figure:: ../figures/dmo_gaussien.png
   :width: 75%

   Enveloppe d'un faisceau He-Ne (:math:`\lambda = 632{,}8` nm) de col
   :math:`w_0 = 1` mm : au-delà de la distance de Rayleigh :math:`z_R`, le
   faisceau diverge avec un demi-angle :math:`\theta` (tirets).

- **Directivité** : pour un laser He-Ne de col 1 mm, la divergence est
  d'environ 0,2 mrad ; il faut se propager sur plusieurs mètres pour que le
  rayon du faisceau double.
- **Concentration spatiale** : focalisé par une lentille, le faisceau peut
  atteindre un rayon de l'ordre de :math:`\lambda`. Un laser He-Ne de 1 mW
  focalisé par l'œil sur la rétine y produit un éclairement de plus de
  100 W/cm², bien plus que le Soleil (au plus 10 W/cm²) : danger pour
  l'œil.

Applications médicales : assez de photons pour couper les tissus (scalpel
optique) ou, à plus faible éclairement, pour les chauffer (cautérisation).

Monochromaticité : les modes de la cavité
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Une onde ne se maintient dans une cavité linéaire de longueur :math:`L` que
si elle se reboucle en phase après un aller-retour :
:math:`2L = q\lambda`, soit des fréquences discrètes

.. math::

   \nu_q = q\,\frac{c}{2L},

les **modes longitudinaux**, séparés de :math:`c/2L` (quelques centaines de
MHz). Toute cavité bouclée fonctionne (cavité en anneau : :math:`2L` est
remplacé par le périmètre). Un mode oscille s'il est dans la **courbe de
gain** du milieu et si son gain dépasse les **pertes** de la cavité.

.. figure:: ../figures/dmo_modes_laser.png
   :width: 75%

   Modes longitudinaux de la cavité (traits verticaux) et courbe de gain du
   milieu (vert) : seuls les modes dont le gain dépasse les pertes P
   (orange) oscillent, ici 5 modes.

- Fonctionnement naturellement **multimode** : :math:`\Delta\nu \sim
  10^{10}` Hz, soit :math:`\Delta\lambda \sim 0{,}01` nm.
- Fonctionnement **monomode** (pertes sélectives) : :math:`\Delta\nu \sim
  10^6` Hz, :math:`\Delta\lambda \sim 10^{-6}` nm (métrologie,
  télécommunications).
- Fonctionnement **fortement multimode** : laser titane-saphir,
  :math:`\Delta\nu = 4 \times 10^{14}` Hz, :math:`\Delta\lambda \sim 300`
  nm.

Les **lasers accordables** utilisent un niveau bas élargi en bande (Ti:Sa
de 700 à 1100 nm, colorants dans le visible).

**Condition d'oscillation et saturation du gain.** Le gain
:math:`G = P_s/P_e` est proportionnel à l'inversion de population. Pour que
l'intensité se construise, il faut un gain supérieur aux pertes. Le nombre
de photons stimulés étant limité par le pompage, le gain diminue quand la
puissance intracavité augmente (**saturation**) et se stabilise à la valeur
des pertes en régime permanent.

Les lasers impulsionnels
------------------------

Laser déclenché (Q-switch) : impulsions nanosecondes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

On maintient des pertes élevées dans la cavité pendant le pompage :
l'inversion de population, donc le gain, devient très grande (le milieu
stocke l'énergie). On abaisse brusquement les pertes : l'oscillation
s'établit en quelques allers-retours et le niveau haut se vide en une
**impulsion géante**, puis le gain retombe sous les pertes.

Le déclenchement actif utilise une **cellule de Pockels**, cristal
électro-optique commandé en tension qui joue le rôle de « porte de
polarisation ». Données typiques (Nd:YAG) : durée 1 à 100 ns (au minimum un
aller-retour dans la cavité), cadence de quelques Hz à 100 kHz.

**Puissance crête** : pour une durée de 5 ns, une cadence de 10 Hz et une
puissance moyenne de 10 W,

.. math::

   P_{\text{crête}} = \frac{P_{\text{moy}}}{f\,\tau} = 200\ \mathrm{MW}.

Applications : détatouage, ablation, spectroscopie de plasma induit par
laser (LIBS).

Verrouillage de modes : impulsions femtosecondes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

On laisse le laser osciller en continu, mais un modulateur rapide, ouvert
une fois par aller-retour, n'autorise qu'un seul paquet de photons à
circuler dans la cavité. Les modes longitudinaux sont alors **en phase**.
La somme de :math:`N` modes de fréquences :math:`\nu_0 + q\,c/2L` en phase
donne des impulsions répétées à la période :math:`2L/c`, d'autant plus
brèves que :math:`N` est grand.

.. figure:: ../figures/dmo_verrouillage.png
   :width: 75%

   Intensité résultant de la somme de 1, 2, 4 et 6 modes en phase : la
   période reste :math:`2L/c`, les impulsions s'affinent quand le nombre de
   modes augmente.

- La durée d'impulsion ne dépend que de la largeur de la courbe de gain :
  :math:`\tau \approx 1/\Delta\nu` (environ 10 ps pour Nd:YAG, 10 fs pour
  Ti:Sa).
- La cadence ne dépend que de la longueur de la cavité : :math:`f = c/2L`.

Il faut donc un matériau à très large bande de gain (titane-saphir,
colorants, fibres dopées erbium).

Les différents types de lasers
------------------------------

- **Lasers à gaz** : hélium-néon (premier laser à gaz, 1960, 632,8 nm,
  pompage par décharge et transfert d'énergie He → Ne) ; CO\ :sub:`2`
  (infrarouge moyen, 9,6 et 10,6 µm, jusqu'à 100 kW en continu, découpe,
  soudure, chirurgie) ; lasers à gaz ionisé (argon : 488 et 514 nm ;
  krypton : 647 nm) ; **excimères** (ArF 193 nm, KrF 248 nm, XeCl
  308 nm…), dont l'état fondamental instable garantit l'inversion, en
  régime impulsionnel, utilisés en chirurgie réfractive et en
  photolithographie.
- **Lasers solides** : cristal ou verre dopé par des ions (Nd\ :sup:`3+`,
  Ti\ :sup:`3+`, Yb\ :sup:`3+`…). Le **Nd:YAG** est un système à 4 niveaux
  pompé à 808 nm (diode) ou par lampe flash, émettant à 1064 nm (durée de
  vie du niveau haut 240 µs).
- **Diodes lasers** : recombinaisons électron-trou dans un semi-conducteur,
  pompage électrique avec un rendement jusqu'à 60 %, cavité formée par les
  faces clivées (≈ 1 mm). Ce sont les lasers les plus compacts et les plus
  efficaces.
- **Lasers à fibre** : fibre dopée erbium ou ytterbium ; compacts, robustes,
  de forte puissance avec une bonne qualité de faisceau.

**Optique non linéaire.** Sous un champ très intense, le nuage électronique
des atomes n'oscille plus sinusoïdalement : de nouvelles fréquences
apparaissent dans le rayonnement (doublage de fréquence, par exemple le
Nd:YAG doublé à 532 nm).

**Applications** : chirurgie de la cornée (impulsions femtosecondes qui
découpent la cornée à profondeur constante), dermatologie
(laser CO\ :sub:`2`), ophtalmologie, imagerie (microscopie confocale et multiphoton,
OCT), mais aussi télécommunications, télémétrie Terre-Lune, nettoyage
d'œuvres d'art, lecture optique.
