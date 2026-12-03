TD2 · Thermistance en pont de Wheatstone
========================================

.. admonition:: Objectifs
   :class: objectives

   - Dimensionner un pont de Wheatstone à partir d'un étalonnage.
   - Comprendre la linéarisation d'un capteur non linéaire par le choix
     d'une résistance du pont.
   - Calculer l'erreur de linéarité et l'erreur d'auto-échauffement.

La température d'une enceinte, comprise entre :math:`-20` °C et 20 °C, est
mesurée par une thermistance :math:`R_c` insérée dans un pont de
Wheatstone alimenté par une tension :math:`E` (figure 1). Les résistances
:math:`R` et :math:`R'` sont fixes ; la résistance du capteur varie avec sa
température :math:`\theta` selon l'étalonnage suivant :

.. list-table::
   :header-rows: 1
   :stub-columns: 1

   * - :math:`\theta` (°C)
     - −20
     - −10
     - 0
     - 10
     - 20
   * - :math:`R_c` (kΩ)
     - 7
     - 4,1
     - 2,5
     - 1,55
     - 1

On veut déterminer :math:`E`, :math:`R` et :math:`R'` pour obtenir les
valeurs suivantes de la tension de déséquilibre :math:`V` du pont :

.. list-table::
   :header-rows: 1
   :stub-columns: 1

   * - :math:`\theta` (°C)
     - −20
     - 0
     - 20
   * - :math:`V` (V)
     - −2
     - 0
     - 2

.. figure:: ../figures/td2_pont.png
   :width: 50%

   Figure 1 · Pont de Wheatstone : thermistance :math:`R_c`, résistances
   fixes :math:`R` et résistance réglable :math:`R'`.

Questions
---------

1. Donner l'expression, supposée linéaire, :math:`V_l(\theta)` liant la
   tension de sortie à la température. En déduire la sensibilité
   :math:`S = \Delta V_l/\Delta\theta` du montage.

2. Établir l'expression de :math:`V` en fonction de :math:`R_c`. En
   déduire la valeur de :math:`R'`. Quel réglage permet cette résistance ?

3. Établir l'expression suivante de la résistance :math:`R` :

   .. math::

      R = \frac{2\,R_c(20)\,R_c(-20) - R_c(0)\,\left[R_c(20) + R_c(-20)\right]}
               {2\,R_c(0) - \left[R_c(20) + R_c(-20)\right]}

   En déduire :

   - la valeur de :math:`R`, et commenter l'intérêt de cette valeur
     particulière ;
   - la valeur de la tension d'alimentation :math:`E` ;
   - les valeurs exactes de :math:`V` à :math:`-10` °C et 10 °C.

4. Déterminer l'erreur de linéarité :math:`\Delta\theta_l` à :math:`-10` °C
   et 10 °C. Représenter l'allure de l'erreur de linéarité entre
   :math:`-20` °C et 20 °C.

5. Calculer la puissance maximale :math:`P_M` dissipée par le capteur. En
   déduire la température correspondante de la thermistance.

6. La conductance thermique entre le capteur et son milieu est
   :math:`G = 20\ \text{mW/°C}`. Calculer l'auto-échauffement
   :math:`\Delta\theta_j` du capteur lorsque la tension mesurée est
   :math:`V = -1{,}05` V. Discuter l'erreur combinée de linéarité et
   d'auto-échauffement.

7. On modifie le conditionneur en imposant :math:`E = 9` V,
   :math:`V(0\ \text{°C}) = 0` et :math:`V(20\ \text{°C})` maximale.
   Calculer et commenter les nouvelles valeurs de :math:`R'`, :math:`R`,
   :math:`V(20\ \text{°C})` et :math:`V(-20\ \text{°C})`.
