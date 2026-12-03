TD4 · Accéléromètre capacitif
=============================

.. admonition:: Objectifs
   :class: objectives

   - Décomposer un capteur composite en transductions élémentaires.
   - Établir la tension de sortie d'un pont de Sauty.
   - Relier sensibilité et étendue de mesure.
   - Compenser un décalage par une résistance série.

Un capteur d'accélération est constitué d'une masse sismique :math:`m`
portée par une lame en flexion. L'ensemble est forgé dans un support
semi-conducteur et soumis à une accélération :math:`\gamma`
perpendiculaire à l'axe de la lame.

La force d'inertie provoque un déplacement latéral :math:`x` de la masse
dans la direction de l'accélération :

.. math::

   F = K\,x = m\,\gamma,

:math:`K` étant la raideur de la lame.

La masse, métallisée sur ses faces latérales, forme avec deux armatures
fixes A et B deux condensateurs :math:`C_1` et :math:`C_2`. Sans flexion
(:math:`x = 0`), les deux condensateurs ont la même épaisseur de
diélectrique :math:`d` et sont identiques : :math:`C_1 = C_2 = C_0`. Le
déplacement :math:`x` de la masse entre les deux armatures rapproche l'une
et éloigne l'autre, ce qui fait varier :math:`C_1` et :math:`C_2` en sens
opposés.

Les deux condensateurs sont montés en pont de Sauty avec deux résistances
fixes :math:`R` (figure 1). Le pont est alimenté par une tension
alternative :math:`e = E\sin(\omega_0 t)` et délivre une tension de mesure
:math:`V_m`.

Applications numériques : :math:`m = 100` mg,
:math:`K = 10^3\ \text{N/m}`, :math:`d = 100\ \mu\text{m}`,
:math:`E = 1` V, :math:`C_0 = 10^{-10}` F,
:math:`R = 5\ \text{k}\Omega`,
:math:`\omega_0 = 2\times10^6\ \text{rad/s}`.

.. figure:: ../figures/td4_sauty.png
   :width: 50%

   Figure 1 · Pont de Sauty : condensateurs :math:`C_1`, :math:`C_2` du
   capteur et résistances fixes :math:`R`.

Questions
---------

1. Décomposer la fonction de transfert :math:`V_m(\gamma)` en
   transductions élémentaires et donner la structure (corps d'épreuve et
   capteurs simples) du capteur composite correspondant.

2. Établir l'expression de :math:`V_m` en fonction de :math:`C_1` et
   :math:`C_2` et montrer que

   .. math::

      V_m = \frac{E}{2}\,\frac{1/C_2 - 1/C_1}{1/C_2 + 1/C_1}\,\sin\omega_0 t.

   Déterminer la plage de variation :math:`\Delta X` du déplacement
   :math:`x` et en déduire :

   - l'étendue de mesure :math:`\Delta\gamma` du capteur ;
   - l'excursion, en module, :math:`\Delta V` de la sortie.

   Quelle est l'influence de :math:`d` sur la sensibilité et l'étendue de
   mesure ?

3. Exprimer :math:`C_1` et :math:`C_2` en fonction de :math:`C_0`,
   :math:`x` et :math:`d`. En déduire la sensibilité :math:`S` (expression
   littérale et valeur numérique) définie par :math:`V_m = e\,S\,\gamma`.
   Quelle relation lie :math:`S` à l'étendue de mesure
   :math:`\Delta\gamma` ? Calculer le module :math:`I` du courant dans la
   branche capacitive du pont.

4. Un étalonnage à deux températures donne le module de la tension à
   vide :

   - :math:`T_1 = 25` °C : :math:`V_m(0) = 2{,}2` mV ;
   - :math:`T_2 = 50` °C : :math:`V_m(0) = 2{,}4` mV.

   Quelle imperfection du pont de Sauty cet étalonnage révèle-t-il ?
   Donner l'emplacement d'une résistance série :math:`r` de compensation.
   Exprimer :math:`r` en fonction de :math:`V_m(0)`. En déduire sa valeur
   de référence et son coefficient thermique.

5. Discuter l'influence de la fréquence d'alimentation sur la mesure.
