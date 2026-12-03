TP3 · Capteurs de température
=============================

.. admonition:: Objectifs
   :class: objectives

   - Étudier et mettre en œuvre un capteur de température intégré AD590,
     sans amplification du signal.
   - Linéariser une thermistance par une résistance en parallèle.

**Matériel** : capteurs AD590 et thermistance, alimentation variable,
résistances fixes et variables, multimètre de précision, four étalonneur.

.. note::

   Pour gagner du temps, l'AD590 et la thermistance sont étalonnés
   simultanément dans le four.

1 · Capteur AD590 (Analog Devices)
----------------------------------

Étendue de mesure : :math:`-55` à 150 °C. Sensibilité nominale :
1 µA/K. Consultez sa documentation technique.

Principe de fonctionnement
~~~~~~~~~~~~~~~~~~~~~~~~~~

Pour un transistor monté en diode (:math:`V_{CE} = V_{BE}`), le courant
d'émetteur s'écrit

.. math::

   I = I_0 \exp\!\left(\frac{q V_{BE}}{k T}\right),

avec :math:`k = 1{,}3805\times10^{-23}` J/K la constante de Boltzmann,
:math:`q = 1{,}6021\times10^{-19}` C la charge de l'électron et :math:`T`
la température absolue du circuit. Dans le circuit de l'AD590, deux
transistors identiques forment un miroir de courant, et l'un des
transistors de la paire de mesure est fait de 8 transistors identiques en
parallèle. On peut montrer qu'alors :math:`I_T = 10^{-6}\,T` (A, K).

- Quel est l'intérêt d'un capteur qui fournit un courant, et non une
  tension, proportionnel au mesurande ?
- Le capteur est mis en série avec une résistance de mesure :math:`R_m`.
  Quelle doit être la valeur de :math:`R_m`, et entre quelles limites
  choisir la tension d'alimentation, sachant que :
  :math:`U_{\min} = 4` V, :math:`U_{\max} = 30` V,
  :math:`\theta_{\max} = 120` °C, :math:`\theta_{\min} = -25` °C, et que
  la sensibilité souhaitée est de 10 mV/K ?

Manipulation
~~~~~~~~~~~~

- Le capteur étant supposé linéaire, mesurez sa sensibilité propre et son
  décalage de zéro avec un montage adéquat, et comparez-les aux
  spécifications du constructeur. Prenez comme consignes du calibrateur :
  la température ambiante, puis environ 40, 50 et 60 °C.
- Calculez et construisez un montage qui fournit une tension
  proportionnelle à la température en °C, de sensibilité 10 mV/°C.
  Vérifiez son étalonnage en quelques points de la gamme.

2 · Thermistance
----------------

Les thermistances sont des capteurs de température résistifs, très
sensibles et fortement non linéaires. On peut les linéariser
approximativement sur un domaine restreint en plaçant, en parallèle sur
la résistance :math:`R_c` du capteur, une résistance de linéarisation
:math:`R` à calculer. On note :math:`R_l = R_c /\!/ R` la résistance de la
sonde linéarisée.

.. figure:: ../figures/tp3_linearisation.png
   :width: 35%

   Linéarisation par une résistance parallèle.

Principe
~~~~~~~~

Les courbes :math:`R_c(\theta)` et :math:`R_l(R_c)` présentent des
non-linéarités de sens opposés. Elles peuvent donc se compenser dans un
domaine restreint :math:`\theta_1 < \theta < \theta_2`, où
:math:`R_l(\theta)` devient quasi linéaire.

Méthode
~~~~~~~

On choisit :math:`R` de sorte que

.. math::

   R_l\!\left(\frac{\theta_1 + \theta_2}{2}\right)
   = \frac{1}{2}\left[R_l(\theta_1) + R_l(\theta_2)\right],

ce qui donne, pour :math:`\theta_1 = 40` °C et :math:`\theta_2 = 60` °C,

.. math::

   R = \frac{2\,R_c(60)\,R_c(40) - R_c(50)\left[R_c(40) + R_c(60)\right]}
            {2\,R_c(50) - R_c(40) - R_c(60)}.

Cette condition implique que la courbe :math:`R_l(\theta)` présente un
point d'inflexion en :math:`(\theta_1 + \theta_2)/2`.

Manipulation
~~~~~~~~~~~~

- Étalonnez la thermistance à la température ambiante, puis à environ 40,
  50 et 60 °C. Tracez la courbe.
- Calculez :math:`R` pour une linéarisation entre 40 °C et 60 °C.
- Câblez, et vérifiez la linéarisation entre 40 °C et 60 °C.
