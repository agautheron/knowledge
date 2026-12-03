TP2 · Capteur de pression (KPR)
===============================

.. admonition:: Objectifs
   :class: objectives

   - Lire la documentation d'un capteur et en extraire ses
     caractéristiques.
   - Étalonner un capteur de pression différentielle intégré.
   - Compenser l'offset d'un pont de jauges et réaliser un affichage
     direct.

Présentation
------------

On étudie et on étalonne un capteur de pression différentielle intégré.
Il est constitué d'une membrane en silicium (corps d'épreuve) qui se
déforme sous l'effet de la différence de pression appliquée sur ses deux
ports. Quatre jauges de contrainte, montées en pont de Wheatstone complet,
sont disposées sur la membrane.

En régime élastique, la résistance :math:`R` de chaque jauge varie
linéairement avec la déformation de la membrane, donc avec la pression :

.. math::

   \left|\frac{\Delta R}{R}\right| = A\,\Delta P,

où :math:`A` dépend de la nature des jauges, de leur position sur la
membrane, des caractéristiques mécaniques de celle-ci et de la géométrie
du corps d'épreuve. La disposition des jauges assure un fonctionnement en
pont complet : les jauges d'une même branche varient en sens opposés et
les deux branches sont inversées.

Le banc comprend un calibrateur numérique de pression, dont l'entrée est
reliée à la fois au capteur et à une pompe manuelle. Le calibrateur
affiche la pression relative (à l'atmosphère), ce qui permet d'étalonner
le capteur. Celui-ci est alimenté par une tension continue réglable ; un
multimètre mesure sa tension de sortie :math:`V_m`.

.. figure:: ../figures/tp2_pont.png
   :width: 45%

   Pont de jauges du capteur. Repérez sur la documentation les broches
   d'alimentation et de sortie.

Préparation
-----------

Le capteur est un SCX30DNC (série SCX…C, Sensym / Sensortechnics). Lisez
sa documentation technique et répondez :

1. Quelle est, en psi et en bar, la plage d'utilisation du capteur ?
2. Quelle est la tension d'alimentation maximale ?
3. Quelle est, en mV/V/psi, la sensibilité intrinsèque typique du
   capteur ? Convertissez-la en mV/V/bar.
4. Quel est le sens physique de la résistance d'entrée du capteur ?
   Quelle est sa valeur typique à 25 °C ?

Manipulation
------------

a) Mesurez la résistance d'entrée du capteur. Déduisez-en une estimation
   de la valeur de chaque résistance du pont, sachant qu'elles sont égales
   au repos en première approximation.

b) Après avoir repéré le brochage du capteur, étalonnez-le sous une
   tension d'alimentation de 10 V, entre 0 et 2 bar. Tracez la tension de
   mesure en fonction de la pression appliquée. Déterminez sur ce
   graphique l'offset et la sensibilité intrinsèque du capteur. Concluez.

c) Compte tenu de l'offset mesuré, déterminez l'emplacement et la valeur
   d'une résistance parallèle :math:`R_p` qui équilibre le pont à vide
   (pression différentielle nulle, température ambiante). Cette valeur
   vous semble-t-elle réaliste ? Réalisez la compensation avec deux
   résistances :math:`R_p`.

d) Réalisez un affichage direct de la pression en mmHg.

Conversion d'unités de pression
-------------------------------

.. list-table::
   :header-rows: 1
   :stub-columns: 1

   * -
     - Pa
     - bar
     - kg/cm²
     - atm
     - g/cm²
     - mmHg
     - mbar
     - psi
   * - 1 Pa
     - 1
     - 10\ :sup:`−5`
     - 1,02·10\ :sup:`−5`
     - 0,987·10\ :sup:`−5`
     - 1,02·10\ :sup:`−2`
     - 0,75·10\ :sup:`−2`
     - 10\ :sup:`−2`
     - 0,1451·10\ :sup:`−3`
   * - 1 bar
     - 10\ :sup:`5`
     - 1
     - 1,02
     - 0,9869
     - 1020
     - 750
     - 1000
     - 14,51
   * - 1 kg/cm²
     - 0,98·10\ :sup:`5`
     - 0,98
     - 1
     - 0,968
     - 1000
     - 735
     - 980
     - 14,22
   * - 1 atm
     - 1,013·10\ :sup:`5`
     - 1,013
     - 1,033
     - 1
     - 1033
     - 760
     - 1013
     - 14,70
