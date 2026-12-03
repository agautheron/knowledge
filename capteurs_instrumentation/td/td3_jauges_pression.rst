TD3 · Capteur de pression à jauges d'extensométrie
==================================================

.. admonition:: Objectifs
   :class: objectives

   - Relier la pression aux déformations d'un corps d'épreuve, puis aux
     variations de résistance des jauges.
   - Établir la tension de sortie d'un pont complet alimenté en courant.
   - Compenser le décalage et sa dérive thermique par une résistance
     parallèle.
   - Comparer l'alimentation en courant et l'alimentation en tension.

Un capteur de pression :math:`P` est constitué d'un tube (cylindre creux)
d'épaisseur :math:`e` et de diamètre interne :math:`D`, très petit devant
sa longueur. Ce corps d'épreuve en alliage d'acier, de module d'Young
:math:`Y` et de coefficient de Poisson :math:`\nu`, porte quatre jauges
d'extensométrie identiques de facteur de jauge :math:`K` et de résistance
au repos :math:`R_0` (:math:`P = 0`).

Deux jauges :math:`R_L` mesurent la déformation longitudinale
:math:`\varepsilon` (parallèle à l'axe du cylindre) et deux jauges
:math:`R_T` la déformation tangentielle :math:`\varepsilon'`
(perpendiculaire à l'axe). Ces déformations sont liées à la pression par

.. math::

   \varepsilon = \frac{(1 - 2\nu)\,D}{4\,Y e}\,P = \frac{R_L - R_0}{K R_0},
   \qquad
   \varepsilon' = \frac{(2 - \nu)\,D}{4\,Y e}\,P = \frac{R_T - R_0}{K R_0}.

Les jauges sont montées en pont de Wheatstone (figure 1). Alimenté par une
source de courant :math:`I_0`, le pont délivre une tension de mesure
:math:`V_m`.

Applications numériques : :math:`D/e = 80`, :math:`K = 2`,
:math:`R_0 = 5\ \text{k}\Omega`, :math:`\nu = 0{,}2`,
:math:`Y = 2\times10^{11}\ \text{N/m}^2`, :math:`I_0 = 2` mA.

.. figure:: ../figures/td3_pont.png
   :width: 50%

   Figure 1 · Pont complet de jauges alimenté en courant. Les jauges
   longitudinales :math:`R_L` et tangentielles :math:`R_T` occupent des
   bras opposés.

Questions
---------

1. Établir l'expression de :math:`V_m` en fonction de :math:`R_L` et
   :math:`R_T`. Exprimer :math:`R_L` et :math:`R_T` en fonction de
   :math:`P`, puis donner la fonction :math:`V_m(P)`. En déduire la
   pression et les déformations longitudinale et tangentielle pour une
   mesure :math:`V_m = 24` mV.

2. La déformation maximale autorisée en tout point du tube est
   :math:`\varepsilon_M = 0{,}36\ \%` (limite du domaine élastique). En
   déduire la pression maximale :math:`P_M`, qui fixe l'étendue de mesure.
   Exprimer la sensibilité propre du capteur,
   :math:`S = \dfrac{1}{R_0 I_0}\,\dfrac{\partial V_m}{\partial P}`, en
   fonction de :math:`P_M` et :math:`\varepsilon_M`. En donner la valeur en
   µV/V/bar. Discuter le produit :math:`S\,P_M`.

3. Un étalonnage à deux températures du montage alimenté en courant donne
   les tensions à vide suivantes :

   - :math:`T_1 = 25` °C : :math:`V_m(0) = 2{,}25` mV ;
   - :math:`T_2 = 100` °C : :math:`V_m(0) = 2{,}5` mV.

   Quelle imperfection du pont cet étalonnage révèle-t-il ? Donner
   l'emplacement d'une résistance parallèle :math:`R_p` de compensation.
   Exprimer :math:`R_p` en fonction de :math:`V_m(0)`. En déduire sa valeur
   de référence et son coefficient thermique.

4. Déterminer une nouvelle valeur du courant :math:`I_0` donnant une sortie
   en lecture directe (:math:`V_m = 10^n\,P`), sachant que la puissance
   maximale admissible dans chaque jauge au repos est de 10 mW.

5. Le montage est maintenant alimenté par une tension
   :math:`E = R_0 I_0`. Établir :math:`V_m(P)` et comparer au montage
   alimenté en courant.
