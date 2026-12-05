Calibration en puissance d'un laser
===================================

Objet
-----

Mesurer la **courbe consigne → puissance** d'un laser continu : la
puissance émise :math:`P` en fonction de la consigne :math:`x` de
l'alimentation (courant d'une diode laser, pourcentage ou tension de
commande d'un module). On en tire :

- la consigne qui donne une puissance voulue ;
- le seuil, la pente, l'écart à la linéarité et l'hystérésis ;
- la stabilité après mise en chauffe ;
- l'**incertitude** sur la puissance annoncée.

La fiche ne traite pas les lasers impulsionnels (énergie par impulsion,
puissance crête), ni l'étalonnage du puissance-mètre lui-même, qui se fait
dans un laboratoire accrédité. La démarche reprend celle de la norme
ISO 11554 [ISO11554]_.

Principe
--------

Au-dessus du seuil, la puissance d'une diode laser croît linéairement
avec le courant :

.. math::

   P = \eta\,(x - x_{th}), \qquad x > x_{th},

où :math:`\eta` est la pente (mW/mA) et :math:`x_{th}` le seuil. Sous le
seuil, seule l'émission spontanée sort, très faible. À fort courant,
l'échauffement de la jonction fait **fléchir** la courbe ; un module
commandé en pourcentage peut aussi avoir une électronique non linéaire.
On ne suppose donc pas la relation : on la **mesure** point par point, et
la droite ne sert qu'à résumer la partie basse et à repérer les écarts.

La mesure elle-même est simple : un capteur intercepte **tout** le
faisceau et donne :math:`P`. Les difficultés sont ailleurs : choisir le
capteur, l'aligner, régler sa longueur d'onde, attendre qu'il se
stabilise, et estimer l'incertitude.

.. figure:: figures/mop_montage_laser.png
   :width: 100%
   :align: center

   Montage. La consigne :math:`x` commande le courant :math:`I` de la
   diode laser. Un iris coupe la lumière parasite ; le faisceau tombe en
   entier, presque à incidence normale, sur le capteur du
   puissance-mètre, réglé à la longueur d'onde du laser.

Choisir le capteur
------------------

.. list-table::
   :header-rows: 1
   :widths: 22 26 26 26

   * -
     - Photodiode (Si, Ge, InGaAs)
     - Thermopile
     - Pyroélectrique
   * - Gamme
     - 1 nW à 50 mW (avec atténuateur intégré : jusqu'à 1 W)
     - 100 µW à plusieurs kW
     - énergie d'impulsions (µJ à J)
   * - Réponse spectrale
     - forte variation avec :math:`\lambda` : le réglage de longueur
       d'onde est **crucial**
     - presque plate : le réglage de :math:`\lambda` corrige quelques
       pourcents
     - presque plate
   * - Temps de réponse
     - µs
     - 1 à 10 s
     - impulsionnel seulement
   * - Incertitude typique (k = 2)
     - 3 à 5 %
     - 3 à 5 %
     - 3 à 5 %
   * - Pièges
     - saturation au-delà de quelques mW sans atténuateur, lumière
       ambiante, dépend de la polarisation sous incidence oblique
     - dérive du zéro avec la température ambiante, courants d'air,
       lenteur
     - ne mesure pas le continu

Le **seuil de dommage** se compare à la densité de puissance
(W/cm²) et non à la puissance : un faisceau focalisé détruit un capteur
qui supporterait la même puissance sur 5 mm. Le faisceau doit couvrir
moins de 80 % de l'ouverture du capteur, sans être plus petit que le
diamètre minimal indiqué par la notice.

Matériel
--------

- Laser, son alimentation (avec régulation de température, TEC, si elle
  existe), son support fixé au banc.
- Puissance-mètre et capteur adapté (tableau ci-dessus), **avec son
  certificat d'étalonnage** en cours de validité ; câble, logiciel ou
  sortie analogique pour enregistrer.
- Iris, écrans (*beam blocks*), support du capteur sur platine de
  translation.
- Lunettes de protection laser de densité optique suffisante **à la
  longueur d'onde** du laser.
- Thermomètre ou capteur de température du banc.

Sécurité
--------

- Connaître la classe du laser (IEC 60825-1 [IEC60825]_). À partir de la
  classe 3B : zone signalée, accès contrôlé, lunettes adaptées pour
  toutes les personnes présentes, verrouillage de la porte si prévu.
- Faisceau **horizontal**, sous le niveau des yeux ; écrans derrière le
  capteur et sur tous les trajets possibles des réflexions.
- Retirer montres, bagues et outils réfléchissants ; ne pas se pencher au
  niveau du faisceau.
- **Aligner à faible puissance** (juste au-dessus du seuil), puis monter.
- Le capteur réfléchit quelques pourcents : incliner légèrement sa face
  (2 à 5°) pour envoyer cette réflexion sur un écran, **pas** dans le
  laser (une rétroréflexion déstabilise une diode) ni vers l'opérateur.

Mode opératoire
---------------

1. **Mise en chauffe.** Allumer l'alimentation et la régulation de
   température ; laisser le laser émettre à une consigne moyenne pendant
   au moins 30 min (à vérifier avec la série de stabilité, étape 10).
   Allumer le puissance-mètre en même temps.
2. **Noter la configuration** : laser, numéro de série, température de
   consigne, capteur, numéro du certificat, longueur d'onde réglée,
   température du banc.
3. **Régler la longueur d'onde** du puissance-mètre sur celle du laser
   (mesurée au spectromètre si elle est mal connue :
   :doc:`calibration_spectrale`). Une erreur de 10 nm coûte jusqu'à
   quelques pourcents avec une photodiode.
4. **Zéro.** Faisceau coupé par un écran **en amont** du capteur, capteur
   en place : faire le zéro. Pour une thermopile, attendre qu'il soit
   stable (une à deux minutes).
5. **Alignement.** À faible puissance, centrer le faisceau sur le
   capteur. Vérifier que **tout** le faisceau est capté : déplacer le
   capteur de ±1 mm dans chaque direction ; la lecture ne doit pas varier
   de plus que le bruit. Sinon, le faisceau est trop grand (ajouter une
   lentille, rapprocher le capteur) ou mal centré.
6. **Balayage montant.** Du minimum au maximum de la consigne, en 15 à
   25 pas (plus serrés près du seuil). À chaque pas, attendre la
   stabilisation (5 constantes de temps du capteur : 5 à 10 s pour une
   thermopile), puis enregistrer :math:`N = 10` lectures.
7. **Balayage descendant**, mêmes consignes, même procédure.
8. **Contrôle du zéro** en fin de balayage (faisceau coupé). Une dérive
   supérieure à 0.5 % de la plus petite puissance utile impose de
   recommencer avec un zéro plus fréquent.
9. **Mesure au plan d'utilisation.** Si la consigne doit fixer la
   puissance **sur l'échantillon**, refaire 3 points (bas, milieu, haut)
   après les optiques, au plan de l'échantillon : leur rapport à la
   puissance en sortie est la transmission du montage.
10. **Stabilité.** À la consigne de travail, enregistrer une lecture par
    seconde pendant une heure (ou depuis l'allumage, pour mesurer la mise
    en chauffe).
11. Enregistrer ``balayage.csv`` (colonnes ``consigne, sens, P_mW``,
    une ligne par lecture) et ``stabilite.csv`` (``t_s, P_mW``) ;
    analyser avec ``puissance_laser``.

Analyse
-------

.. figure:: figures/mop_courbe_pi.png
   :width: 80%
   :align: center

   En haut, puissance en fonction de la consigne, en montée (points,
   barres à 2 écarts-types) et en descente (carrés) ; droite ajustée
   entre 10 et 50 % de :math:`P_{\max}` (bande verte). En bas, écart à
   cette droite : l'échauffement fait fléchir la courbe de 6 % à
   120 mA.

Le script :

1. moyenne les :math:`N` lectures de chaque consigne et en donne
   l'écart-type ;
2. ajuste la droite **juste au-dessus du seuil** (10 à 50 % de
   :math:`P_{\max}`) : inclure les points hauts, où la courbe fléchit,
   biaiserait le seuil (26 mA au lieu de 30 mA sur les données
   simulées) ;
3. mesure l'hystérésis (écart entre montée et descente) ;
4. **inverse** la courbe mesurée, par interpolation, pour donner la
   consigne d'une puissance voulue : c'est la table à utiliser, pas la
   droite ;
5. calcule la dérive et l'écart-type d'Allan [Allan1966]_ de la série de
   stabilité ;
6. assemble le bilan d'incertitude.

.. figure:: figures/mop_stabilite.png
   :width: 100%
   :align: center

   À gauche, puissance après l'allumage : 3 % de variation pendant la
   mise en chauffe (zone grise). À droite, écart-type d'Allan relatif
   après la mise en chauffe : il diminue comme :math:`\tau^{-1/2}`
   (bruit blanc) jusqu'à une ou deux minutes, puis remonte (dérive). Une
   mesure moyennée sur 1 à 2 min est donc la plus stable.

Sur les données simulées :

.. code-block:: text

   seuil x_th = 29.29, pente eta = 0.7506 mW/unité de consigne
   écart à la droite : max 3.930 mW (6.13 % de Pmax)
   hystérésis montée/descente : max 0.56 %
   répétabilité (écart-type de la moyenne) : 0.093 %
   consigne pour 32.1 mW : 72.28

.. tab:: Python

   :download:`puissance_laser.py <scripts/puissance_laser.py>`

   .. literalinclude:: scripts/puissance_laser.py
      :language: python

.. tab:: MATLAB

   :download:`puissance_laser.m <scripts/puissance_laser.m>`

   .. literalinclude:: scripts/puissance_laser.m
      :language: matlab

Bilan d'incertitude
-------------------

On combine les incertitudes types relatives (méthode du GUM [GUM]_,
grandeurs indépendantes) :

.. math::

   \frac{u_c(P)}{P} = \sqrt{u_{\text{cal}}^2 + u_{\lambda}^2
   + u_{\text{lin}}^2 + u_{\text{rep}}^2 + u_{\text{stab}}^2
   + \left(\frac{u_0}{P}\right)^2},
   \qquad U = 2\,u_c .

.. list-table:: Exemple à 32 mW (thermopile)
   :header-rows: 1
   :widths: 34 26 20 20

   * - Composante
     - Origine
     - :math:`u` (k = 1)
     - :math:`u` (mW)
   * - Étalonnage du capteur, :math:`u_{\text{cal}}`
     - certificat : 5 % à k = 2
     - 2.5 %
     - 0.80
   * - Réglage de longueur d'onde, :math:`u_{\lambda}`
     - notice, longueur d'onde connue à quelques nm
     - 1 %
     - 0.32
   * - Linéarité du capteur, :math:`u_{\text{lin}}`
     - notice
     - 0.5 %
     - 0.16
   * - Répétabilité, :math:`u_{\text{rep}}`
     - écart-type de la moyenne des :math:`N` lectures
     - 0.09 %
     - 0.03
   * - Zéro, :math:`u_0`
     - dérive du zéro entre étapes 4 et 8
     - 3 µW
     - 0.003
   * - Stabilité du laser, :math:`u_{\text{stab}}`
     - écart-type d'Allan à 60 s
     - 0.02 %
     - 0.007
   * - **Composée** :math:`u_c`
     -
     - **2.7 %**
     - **0.88**
   * - **Élargie** :math:`U` (k = 2)
     -
     - **5.5 %**
     - **1.76**

L'étalonnage du capteur domine presque toujours : répéter les lectures
ne rend pas la mesure plus **exacte**, seulement plus **répétable**. Pour
comparer deux puissances mesurées **avec le même capteur** (rapport,
suivi dans le temps), l'étalonnage se simplifie et seules restent la
répétabilité, la stabilité et la linéarité.

Pièges
------

- **Faisceau plus grand que le capteur**, ou halo d'émission spontanée
  autour d'un faisceau de diode : la puissance est sous-estimée. Le test
  de l'étape 5 le détecte.
- **Température.** Le seuil d'une diode augmente avec la température
  (quelques dixièmes de mA par °C) : à courant fixe, la puissance change.
  La courbe n'est valable qu'à la température de consigne notée.
- **Consigne modulée.** Certains modules pilotent la puissance par
  modulation de largeur d'impulsion : le puissance-mètre donne la
  moyenne, correcte, mais une photodiode rapide verra des créneaux.
- **Réflexion vers le laser.** Une rétroréflexion de quelques pourcents
  fait sauter de mode ou varier la puissance d'une diode : incliner le
  capteur, ajouter un isolateur si nécessaire.
- **Thermopile et courants d'air.** Une porte qui s'ouvre change la
  lecture : protéger le capteur, faire le zéro souvent.

Critères d'acceptation
----------------------

- Dérive du zéro (étape 8) inférieure à 0.5 % de la plus petite
  puissance utile.
- Hystérésis inférieure à 1 % au-dessus de :math:`0.1\,P_{\max}`, sinon
  toujours approcher la consigne dans le même sens.
- Courbe strictement croissante sur la gamme utile (l'inversion en
  dépend).
- Écart-type d'Allan à la durée de mesure inférieur au dixième de
  l'incertitude visée.
- Seuil et pente à 10 % des valeurs de la notice, et comparables à la
  calibration précédente (un seuil qui augmente signale le vieillissement
  de la diode).

Fiche de résultats
------------------

.. list-table::
   :header-rows: 1
   :widths: 50 25 25

   * - Grandeur
     - Valeur
     - Unité
   * - Laser, numéro de série, température de consigne
     -
     - °C
   * - Capteur, numéro du certificat, date d'échéance
     -
     -
   * - Longueur d'onde réglée sur le puissance-mètre
     -
     - nm
   * - Date, opérateur, température du banc, durée de chauffe
     -
     - °C, min
   * - Seuil :math:`x_{th}`, pente :math:`\eta`
     -
     - mA, mW/mA
   * - Écart maximal à la droite, hystérésis maximale
     -
     - %
   * - Table consigne → puissance (fichier joint)
     -
     -
   * - Transmission jusqu'au plan d'utilisation
     -
     -
   * - Dérive (%/h), écart-type d'Allan à 1 s et 60 s
     -
     - %
   * - Incertitude élargie :math:`U` (k = 2) à la puissance de travail
     -
     - mW, %
   * - Critères remplis ?
     -
     -

Exercices
---------

Exercice 2.1 · Un seuil trop bas
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

En ajustant une droite sur **tous** les points au-dessus de
:math:`0.2\,P_{\max}`, on trouve un seuil de 26.4 mA, et 29.3 mA en se
limitant à 10–50 % de :math:`P_{\max}`. Lequel croire, et pourquoi ?

.. solution::

   Le second. La courbe fléchit à fort courant (échauffement) : les
   points hauts tirent la pente vers le bas, et la droite, moins pentue,
   coupe l'axe plus tôt. Juste au-dessus du seuil, la courbe est
   linéaire et l'extrapolation fiable. Le résidu de la droite sur toute
   la gamme (6 % à 120 mA) montre que ce fléchissement est réel.

Exercice 2.2 · Mesurer plus souvent ?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pour réduire l'incertitude de 5.5 % (k = 2), un collègue propose de
prendre 100 lectures par consigne au lieu de 10. Qu'en pensez-vous ?

.. solution::

   La répétabilité passerait de 0.09 % à 0.03 % : l'incertitude composée
   ne changerait pas (2.7 %), car elle est dominée par l'étalonnage du
   capteur (2.5 %). Il faut un capteur mieux étalonné, ou un raccordement
   direct à une référence. Au-delà d'une minute, la dérive du laser
   ferait même **augmenter** l'écart-type (écart-type d'Allan).

Références
----------

.. [IEC60825] IEC 60825-1:2014, *Safety of laser products – Part 1:
   Equipment classification and requirements*.
.. [ISO11554] ISO 11554:2017, *Optics and photonics – Lasers and
   laser-related equipment – Test methods for laser beam power, energy
   and temporal characteristics*.
.. [Allan1966] D. W. Allan, “Statistics of atomic frequency standards”,
   *Proceedings of the IEEE* **54**, 221–230 (1966).
