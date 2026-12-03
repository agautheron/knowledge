TD1 · Capteur de température intégré
====================================

.. admonition:: Objectifs
   :class: objectives

   - Établir la tension de sortie d'un montage différentiel comportant un
     capteur en source de courant.
   - Dimensionner le conditionneur (sensibilité, plage de tension,
     équilibre au repos).
   - Calculer une incertitude de mesure et l'effet de l'impédance d'entrée
     du voltmètre.
   - Compenser un décalage et estimer l'erreur d'auto-échauffement.

Un capteur de température intégré se comporte en source de courant
:math:`I` liée à la température Celsius :math:`\theta` du capteur par

.. math::

   I = a\,\theta + I_0,

:math:`a` étant sa sensibilité et :math:`I_0` un courant constant.

Le capteur est conditionné par une tension :math:`E` alimentant un circuit
comportant le capteur, deux résistances :math:`R` et une résistance
:math:`R'` (figure 1). Les valeurs de :math:`E`, :math:`R` et :math:`R'`
sont ajustées pour avoir :

- une sensibilité :math:`S = \Delta V/\Delta\theta = 10\ \text{mV/°C}` ;
- une tension :math:`U` aux bornes du capteur telle que
  :math:`4 < U < 6{,}5\ \text{V}` pour une étendue de mesure de
  :math:`-50` °C à 200 °C ;
- un montage équilibré au repos (:math:`V = 0` pour :math:`\theta = 0`).

La tension de sortie :math:`V` est mesurée avec un voltmètre dont
l'incertitude est de ±0,2 % de la lecture + 0,06 % du calibre. Il a trois
calibres : 10 V, 1 V et 0,1 V.

Applications numériques : :math:`a = 10^{-6}\ \text{A/°C}`,
:math:`I_0 = 300\ \mu\text{A}`.

.. figure:: ../figures/td1_montage.png
   :width: 55%

   Figure 1 · Montage différentiel. Le capteur, en haut à gauche, impose le
   courant :math:`I(\theta)` dans sa branche ; :math:`U` est la tension à
   ses bornes.

Questions
---------

1. Établir l'expression littérale de la tension :math:`V` en fonction de
   la température :math:`\theta`. En déduire les valeurs de :math:`E`,
   :math:`R` et :math:`R'`.

2. Le voltmètre mesure :math:`V_{m1} = 1{,}50` V. Quelle est la
   température :math:`\theta_1` correspondante ? Calculer l'intervalle
   d'incertitude absolue :math:`\Delta\theta_1`. Que devient
   :math:`\Delta\theta_1` avec un voltmètre d'impédance d'entrée
   :math:`R_i > 800\ \text{k}\Omega`, puis
   :math:`R_i > 800\ \text{M}\Omega` ?

3. Lors d'un étalonnage au repos (:math:`\theta = 0`), on mesure une
   tension :math:`V_0 = 6` mV. Déterminer la position d'une résistance
   série :math:`r` de compensation du décalage :math:`V_0`. En donner la
   valeur.

4. Exprimer la puissance électrique dissipée par le capteur en fonction
   de :math:`\theta`. En déduire sa valeur maximale et l'erreur
   d'auto-échauffement :math:`\Delta\theta_M` correspondante, sachant que
   la conductance thermique entre le capteur et son milieu est
   :math:`G = 2\ \text{mW/°C}`. Comparer :math:`\Delta\theta_M` à
   :math:`\Delta\theta_1` et commenter.

5. On désire limiter la tension :math:`U` aux bornes du capteur à la plage
   4 V – 4,5 V pour la même étendue de mesure (:math:`-50` °C à 200 °C).
   Déterminer les nouvelles valeurs de :math:`E`, :math:`R` et :math:`R'`
   permettant :

   - d'avoir :math:`4\ \text{V} \le U \le 4{,}5\ \text{V}` ;
   - la sensibilité la plus élevée ;
   - un montage équilibré au repos (:math:`V = 0` pour :math:`\theta = 0`).

   Donner et commenter les valeurs de la sensibilité et de
   l'auto-échauffement maximal.

6. Pour une mesure à distance, le capteur intégré AD590 est relié au pont
   par deux fils de cuivre de résistivité
   :math:`\rho = 10^{-6}\ \Omega\cdot\text{cm}`, de longueur
   :math:`L = 500` m et de section :math:`s = 0{,}1\ \text{mm}^2` chacun.
   Calculer la résistance :math:`r` de chaque fil. Y a-t-il un effet sur la
   mesure de température ?
