TP4 · Capteur de pesage à jauges d'extensométrie
================================================

.. admonition:: Objectifs
   :class: objectives

   - Étudier un capteur de force à jauges destiné au pesage industriel.
   - L'étalonner, compenser son décalage et réaliser une lecture directe.

**Matériel** : capteur BEF-F5 de portée 5 kg avec plateau, masses
marquées, alimentation variable, multimètre de précision.

Principe de la mesure
---------------------

Le capteur est une double lame en flexion, encastrée à une extrémité sur
une potence. Le poids de la masse pesée, appliqué à l'extrémité libre,
déforme la lame et les quatre jauges qui y sont collées. La variation de
résistance des jauges permet de déterminer la masse.

Le corps d'épreuve présente quatre zones de déformation optimale, notées
1 à 4 : les zones 1 et 4 sont en traction (déformation positive), les
zones 2 et 3 en compression (déformation négative).

Les jauges d'extensométrie sont des capteurs résistifs dont la variation
relative de résistance est proportionnelle à la déformation relative
subie :

.. math::

   \frac{\Delta R}{R} = K\,\frac{\Delta l}{l} = S\,m,

où :math:`K` est le facteur de jauge (quelques unités pour des jauges
métalliques), :math:`m` la masse pesée et :math:`S` la sensibilité propre
du capteur. Les jauges sont montées en pont de Wheatstone : la résistance
:math:`R_i` occupe la zone :math:`i` du corps d'épreuve.

.. figure:: ../figures/tp4_compensation.png
   :width: 50%

   Pont de jauges et résistances parallèles de compensation possibles
   :math:`R_{P1}`, :math:`R_{P2}` (en pointillés).

Préparation
-----------

Les mesures sont des mesures de précision : faites ou refaites le zéro du
multimètre si nécessaire. Le capteur est alimenté sous une tension
:math:`E` d'environ 9 V. Pourquoi faut-il la mesurer avec exactitude, en
charge ?

1. Mesures préliminaires, à température ambiante, capteur non alimenté et
   à vide : comment déterminer la résistance des jauges montées en pont
   complet ?

2. Sensibilité propre :math:`S` et décalage :math:`V_0` du capteur,
   définis par

   .. math::

      V_m = E\,S\,m + V_0.

   Quelles mesures faut-il faire ? Quel est l'intérêt d'utiliser la
   sensibilité propre ? Quel inconvénient le décalage :math:`V_0`
   entraîne-t-il ?

3. Comment compenser le décalage ? Déterminer l'emplacement
   (:math:`R_{P1}` et/ou :math:`R_{P2}`) et la valeur d'une résistance
   parallèle de compensation en fonction de :math:`V_0`. Dans quel cas
   faut-il une ou deux résistances ?

Manipulation
------------

Étalonnez le capteur avec les masses marquées, réalisez la compensation
du décalage, puis un montage à lecture directe de la masse.
