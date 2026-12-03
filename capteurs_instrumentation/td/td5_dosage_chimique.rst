TD5 · Dosage d'une espèce chimique
==================================

.. admonition:: Objectifs
   :class: objectives

   - Analyser un capteur composite (chimique → thermique → électrique).
   - Manipuler les unités des constantes d'une loi d'étalonnage.
   - Propager une incertitude de mesure à travers deux transductions.

La teneur d'un mélange gazeux en une espèce chimique est mesurée par son
effet sur la conduction thermique du fluide en contact avec un élément
chauffant. Un récipient contient le mélange, l'élément chauffant et un
capteur de température intégré.

La température d'équilibre :math:`T` (en °C) du fluide est liée à la
concentration :math:`X` (en mol/L) de l'espèce à doser par

.. math::

   T = a\,(1 - b\,X),

:math:`a` et :math:`b` étant des constantes.

La température est mesurée par un capteur intégré qui délivre un courant

.. math::

   I = \lambda\,T + I_0,

:math:`\lambda` étant sa sensibilité et :math:`I_0` un courant constant.

Le capteur est conditionné par une tension :math:`E` alimentant un montage
différentiel comportant le capteur, deux résistances :math:`R` et une
résistance :math:`R'` fixes (figure 1). :math:`R` et :math:`R'` sont
ajustées pour avoir une tension de sortie :math:`V = S_T\,T`, :math:`S_T`
étant la sensibilité thermique.

Applications numériques : :math:`E = 6` V,
:math:`\lambda = 1\ \mu\text{A/°C}`, :math:`I_0 = 300\ \mu\text{A}`,
:math:`S_T = 4\ \text{mV/°C}`, :math:`a = 100`, :math:`b = 50`.

.. figure:: ../figures/td5_montage.png
   :width: 55%

   Figure 1 · Montage différentiel du capteur intégré ; :math:`I'` est le
   courant dans la branche :math:`R'`, :math:`R`.

Les questions sont indépendantes. Donner les expressions littérales avant
les applications numériques.

Questions
---------

1. Déterminer les dimensions et unités des constantes :math:`a` et
   :math:`b`. Quelles seraient leurs valeurs numériques si :math:`X` était
   exprimée en mmol/L ?

2. Déterminer l'étendue de mesure en mol/L, sachant que l'installation
   exige une température :math:`T` comprise entre 0 et 100 °C.

3. On mesure :math:`V_1 = 360` mV avec une précision de ±1 %. En déduire
   la température :math:`T_1` puis la concentration :math:`X_1`. Calculer
   les incertitudes absolues sur :math:`T_1` et sur :math:`X_1` dues à
   l'imprécision sur :math:`V_1`.

4. Déterminer (expression littérale et valeur numérique) la sensibilité
   chimique du montage :math:`S_X = \Delta V/\Delta X`.

5. Déterminer la valeur de :math:`R`. Calculer le courant :math:`I'`
   traversant :math:`R'` et en déduire la valeur de :math:`R'`.
