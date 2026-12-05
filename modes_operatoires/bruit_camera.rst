Caractérisation du bruit d'une caméra (EMVA 1288)
=================================================

Objet
-----

Mesurer le gain de conversion :math:`K`, le rendement quantique, le bruit
d'obscurité, la saturation, la dynamique, le courant d'obscurité et les
non-uniformités (DSNU, PRNU) d'une caméra, avec un banc inspiré de la norme
EMVA 1288 [EMVA1288]_ et un matériel de salle de TP. Les notions utilisées
(modèle linéaire, courbe de transfert photonique) sont exposées dans le
cours :doc:`/bruit_acquisition/index`, chapitres
:doc:`1 </bruit_acquisition/01_modele>` et
:doc:`2 </bruit_acquisition/02_cameras>`.

Ce protocole suit l'esprit de la norme EMVA 1288 : mêmes grandeurs, même
méthode (paires d'images, courbe de transfert photonique, moyennage pour
les non-uniformités). Il s'en écarte sur quelques points pour rester
réalisable en une demi-journée, avec moins de niveaux d'éclairement et une
mesure d'éclairement moins exigeante. Les résultats ne sont donc pas
« certifiés EMVA 1288 », mais ils sont comparables aux fiches publiées par
les fabricants.

Principe
--------

.. figure:: /bruit_acquisition/figures/bru_montage.png
   :width: 100%
   :align: center

   Banc de caractérisation. Une LED éclaire un diffuseur de diamètre
   :math:`D`, placé à une distance :math:`d \gg D` du capteur. L'ensemble
   est enfermé dans une enceinte noire. La photodiode de référence, placée
   dans le plan du capteur, mesure l'éclairement :math:`E`. Le nombre de
   photons par pixel s'en déduit par l'aire :math:`A` d'un pixel et le
   temps de pose.

Le diffuseur, vu depuis le capteur, est une source **sans optique** qui
éclaire le capteur sous un nombre d'ouverture :math:`f_\# = d/D`. La
norme impose :math:`f_\# = 8` : l'éclairement est alors uniforme à mieux
que quelques pourcents sur un capteur de taille courante (il décroît en
:math:`\cos^4\theta` du centre au bord, voir le
:doc:`chapitre 3 </radiometrie/03_transferts>` des notes de
radiométrie), et les microlentilles reçoivent la lumière sous des angles
représentatifs d'un usage réel.

Le nombre moyen de photons par pixel vaut

.. math::

   \mu_p = \frac{A\,E\,t_{\text{exp}}\,\lambda_0}{hc},
   \qquad E = \frac{I_{\text{ref}}}{\mathcal{R}_{\text{ref}}(\lambda_0)\,
   A_{\text{ref}}},

où :math:`I_{\text{ref}}` est le photocourant de la photodiode de
référence placée à l'endroit du capteur. On mesure :math:`E` **avant et
après** la série d'acquisitions, pour vérifier la stabilité de la source.

.. note::

   Si l'on ne dispose d'aucun détecteur étalonné, on peut tout de même
   mesurer :math:`K`, :math:`\sigma_d`, :math:`\mu_{e,\text{sat}}`, la
   dynamique, la DSNU, la PRNU et le courant d'obscurité : seule la
   courbe de transfert photonique est nécessaire. Seuls le rendement
   quantique et le seuil de détection en photons demandent :math:`\mu_p`.

Matériel
--------

- La caméra à caractériser, **sans objectif**.
- Une source quasi monochromatique et stable : une LED de largeur
  spectrale inférieure à 50 nm, alimentée en **courant constant**.
- Un diffuseur (verre dépoli, opale) de diamètre :math:`D`, éclairé par la
  LED, qui joue le rôle de source étendue homogène.
- Une enceinte noire (boîte, tube, tissu noir) enfermant le tout.
- Un détecteur de référence étalonné : photodiode de sensibilité
  :math:`\mathcal{R}_{\text{ref}}` connue et de surface
  :math:`A_{\text{ref}}`, ou puissance-mètre.
- Un thermomètre (la température du capteur, si la caméra la fournit).

Sécurité
--------

- La LED est sans danger à ces niveaux, mais une LED UV ou bleue de forte
  puissance se regarde à travers le diffuseur, jamais directement.
- Ne pas laisser le capteur nu exposé à la poussière : remettre le
  bouchon dès que possible.

Mode opératoire
---------------

Réglages de la caméra
~~~~~~~~~~~~~~~~~~~~~

Ces réglages sont la première source d'erreur. Avant toute mesure :

- **désactiver tous les automatismes** : gain automatique, exposition
  automatique, balance des blancs ;
- **désactiver tous les traitements** : correction gamma (:math:`\gamma =
  1`), correction de pixels défectueux, réduction de bruit, correction de
  plage uniforme, accentuation ;
- choisir le **format brut** de plus grande profondeur (``Mono12``,
  ``Mono16``) ; pour un capteur couleur, n'utiliser qu'un canal de la
  matrice de Bayer, sans dématriçage ;
- fixer le **gain analogique** (la caractérisation n'est valable que pour
  ce gain ; on la refait pour chaque gain utilisé) ;
- régler l’**offset** (*black level*) pour que l'histogramme d'une image
  d'obscurité ne touche pas zéro : un histogramme tronqué fausse la
  moyenne et la variance d'obscurité ;
- laisser la caméra **chauffer** au moins 30 minutes, jusqu'à ce que la
  température du capteur soit stable, et la noter.

Les acquisitions
~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 8 32 30 30

   * - Série
     - Acquisitions
     - Paramètre varié
     - Grandeurs obtenues
   * - A
     - à chaque pas, 2 images éclairées et 2 images d'obscurité
     - temps de pose (ou éclairement), au moins 30 pas de 0 à la
       saturation (50 pour la norme)
     - :math:`K`, :math:`\eta`, :math:`\sigma_d`, saturation, SNR,
       linéarité
   * - B
     - :math:`L` images d'obscurité, :math:`L` images éclairées à 50 % de
       la saturation (:math:`L \geq 16`, idéalement 100)
     - aucun
     - DSNU, PRNU, cartes de bruit, spectre spatial
   * - C
     - 2 images d'obscurité par pas
     - temps de pose, de 0 au maximum utile
     - courant d'obscurité (par la moyenne et par la variance)
   * - D (facultatif)
     - série C à plusieurs températures
     - température
     - température de doublement :math:`T_d`

Quelques conseils :

- **Faire varier le temps de pose** plutôt que l'éclairement : c'est plus
  simple et plus reproductible qu'un changement de courant de LED, et
  l'éclairement reste mesuré une seule fois. Il faut alors des paires
  d'obscurité **à chaque temps de pose**, car le signal d'obscurité en
  dépend. Si l'on utilise des poses longues avec un fort courant
  d'obscurité, mieux vaut faire varier l'éclairement à temps de pose fixe.
- Répartir les pas **régulièrement en** :math:`\mu_p` (la norme demande
  des pas réguliers), en ajoutant quelques pas rapprochés près de zéro et
  près de la saturation.
- Ne **jamais** utiliser d'images où plus de quelques pixels sont saturés
  pour le calcul de :math:`K` : la variance s'effondre et fausse la pente.
- Conserver les images brutes : on doit pouvoir refaire l'analyse.

Analyse
-------

Le script ``emva_analyse`` calcule, pour chaque pas de la série A, la
moyenne et la variance temporelle par la méthode de la paire, retire
l'obscurité, ajuste la courbe de transfert photonique sur la zone
linéaire (0 à 70 % de la saturation), puis en déduit toutes les
grandeurs. La fonction ``non_uniformites`` traite la série B. Exécuté sans
argument, le script tourne sur une caméra simulée et doit retrouver
:math:`K = 0.42` DN/e⁻, :math:`\eta = 0.55` et :math:`\sigma_d = 7` e⁻.

.. tab:: Python

   :download:`emva_analyse.py <scripts/emva_analyse.py>`

   .. literalinclude:: scripts/emva_analyse.py
      :language: python

.. tab:: MATLAB

   :download:`emva_analyse.m <scripts/emva_analyse.m>`,
   :download:`non_uniformites.m <scripts/non_uniformites.m>`,
   :download:`photons_par_pixel.m <scripts/photons_par_pixel.m>`

   .. literalinclude:: scripts/emva_analyse.m
      :language: matlab

   .. literalinclude:: scripts/non_uniformites.m
      :language: matlab

Pour la série C, on trace :math:`\mu_{y,d}` et :math:`\sigma_{y,d}^2` en
fonction du temps de pose. Les pentes, divisées respectivement par
:math:`K` et par :math:`K^2`, donnent deux estimations du courant
d'obscurité :math:`\mu_I` en e⁻/s.

Critères d'acceptation
----------------------

Un résultat de caractérisation se juge à sa **cohérence**. Avant de
l'annoncer, vérifier que :

- la courbe de transfert photonique est bien une droite jusqu'à environ
  70 % de la saturation, et que les résidus de l'ajustement ne présentent
  pas de courbure ;
- la réponse :math:`\mu_y - \mu_{y,d}` est linéaire en :math:`\mu_p` :
  la norme définit l’**erreur de linéarité** comme l'écart relatif maximal
  à la droite ajustée entre 5 % et 95 % de la saturation ; elle est
  typiquement inférieure à 1 % ;
- les deux estimations du courant d'obscurité (moyenne et variance)
  concordent à 20 % près ;
- la variance d'obscurité :math:`\sigma_{y,d}^2` dépasse largement
  :math:`1/12` DN² (sinon, la quantification masque le bruit : augmenter
  le gain) ;
- l'éclairement mesuré avant et après la série n'a pas varié de plus de
  1 % ;
- les valeurs sont du même ordre que celles de la fiche du fabricant.

Fiche de résultats
------------------

.. list-table::
   :header-rows: 1
   :widths: 45 20 35

   * - Grandeur
     - Unité
     - Valeur
   * - Longueur d'onde, gain, température, profondeur
     -
     -
   * - Gain de conversion :math:`K` (et :math:`1/K`)
     - DN/e⁻ (e⁻/DN)
     -
   * - Rendement quantique :math:`\eta`
     - %
     -
   * - Bruit d'obscurité :math:`\sigma_d` (à :math:`t_{\text{exp}}` min.)
     - e⁻
     -
   * - Capacité de saturation :math:`\mu_{e,\text{sat}}`
     - e⁻
     -
   * - Seuil de détection :math:`\mu_{p,\min}`
     - photons
     -
   * - Dynamique
     - dB
     -
   * - SNR maximal
     - dB
     -
   * - Erreur de linéarité
     - %
     -
   * - Courant d'obscurité :math:`\mu_I`
     - e⁻/s
     -
   * - DSNU
     - e⁻
     -
   * - PRNU
     - %
     -

Liste de contrôle
-----------------

.. admonition:: Avant de quitter la salle de TP
   :class: tip

   - Les automatismes et traitements de la caméra étaient désactivés, et
     les réglages sont notés (gain, offset, format, température).
   - L'histogramme d'obscurité ne touche pas zéro.
   - Chaque pas de la série A comporte deux images éclairées **et** deux
     images d'obscurité au même temps de pose.
   - La série atteint la saturation, avec plusieurs pas au-delà.
   - L'éclairement a été mesuré avant et après la série.
   - Les images brutes sont sauvegardées dans un format sans perte, avec
     un fichier décrivant les conditions de mesure.
   - L'analyse sur les données simulées redonne les paramètres attendus.

Exercices
---------

Exercice 1.1 · Nombre de photons
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Une photodiode de référence de :math:`1\ \text{cm}^2` et de sensibilité
0.30 A/W à 525 nm, placée dans le plan du capteur, délivre 85 nA. Les
pixels font :math:`3.45\ \mu\text{m}` de côté.

1. Calculer l'éclairement.
2. Calculer le nombre de photons par pixel pour un temps de pose de 10 ms.
3. La capacité de saturation est de 10 500 e⁻ et :math:`\eta = 0.65`.
   Quel temps de pose donne la saturation ?

.. solution::

   1. :math:`E = 85\times10^{-9}/(0.30 \times 10^{-4}) = 2.8\times10^{-3}\
      \text{W}\cdot\text{m}^{-2}`.
   2. :math:`A = 1.19\times10^{-11}\ \text{m}^2` ;
      :math:`\mu_p = 1.19\times10^{-11} \times 2.8\times10^{-3} \times
      10^{-2} \times 525\times10^{-9}/(1.99\times10^{-25}) = 890` photons.
   3. Il faut :math:`10\,500/0.65 = 16\,200` photons, soit
      :math:`t_{\text{exp}} = 10 \times 16\,200/890 = 182` ms. Une série de
      30 pas ira donc de 0 à environ 200 ms, par pas d'environ 7 ms.

Exercice 1.2 · Diagnostic
~~~~~~~~~~~~~~~~~~~~~~~~~

Pour chacune des observations suivantes, proposer une cause et un remède.

1. La courbe de transfert photonique est une droite, mais sa pente varie
   de 20 % d'un jour à l'autre.
2. La variance d'obscurité vaut 0.05 DN².
3. La courbe de transfert s'infléchit vers le bas dès 40 % de la
   saturation.
4. La PRNU mesurée vaut 8 %.

.. solution::

   1. Un réglage a changé entre les deux mesures (gain analogique, mode de
      lecture, profondeur), ou un traitement automatique est actif.
      Vérifier et noter tous les réglages.
   2. Inférieure à :math:`1/12` : l'histogramme d'obscurité est tronqué à
      zéro (offset trop faible) ou le signal est quantifié trop grossièrement
      (gain trop faible). Augmenter l'offset, puis le gain.
   3. Une partie des pixels sature avant les autres : éclairement non
      uniforme (diffuseur trop proche, :math:`f_\#` trop faible) ou forte
      PRNU. On peut aussi avoir une non-linéarité du capteur ou un écrêtage
      numérique. Restreindre l'analyse à une zone centrale et vérifier
      l'uniformité.
   4. La non-uniformité de l'éclairement a été comptée comme PRNU. Retirer
      la tendance de basse fréquence de l'image moyenne (ajustement d'une
      surface de bas degré) ou améliorer l'homogénéité du montage.

Références
----------

.. [EMVA1288] European Machine Vision Association, *EMVA Standard 1288:
   Standard for characterization of image sensors and cameras*,
   version 4.0 (2021).
