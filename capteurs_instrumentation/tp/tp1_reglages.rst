TP1 · Réglages : alimentation et multimètre
===========================================

.. admonition:: Objectifs
   :class: objectives

   - Prendre en main les instruments de base des TP suivants.
   - Mettre en évidence l'influence des câbles dans une mesure
     d'impédance.
   - Régler finement la tension de sortie d'un pont diviseur.

Ce premier TP sert à prendre contact avec les instruments et les méthodes
utilisés dans les TP suivants. Il comporte deux expériences :

a) l'influence des câbles de liaison dans les mesures d'impédance ;
b) une méthode de réglage fin d'un pont diviseur.

1 · Mesure de résistance
------------------------

Le multimètre est un Keithley DMM2000 (6½ digits). Repérez comment changer
de fonction de mesure (voltmètre, ohmmètre, ampèremètre). Compensez
l'offset en mode ohmmètre à l'aide du cavalier fourni (équivalent à un
court-circuit). Expliquez ce qu'est la compensation d'offset.

.. warning::

   Il faut compenser l'offset à chaque changement de fonction.

Dans son principe, un ohmmètre est une source de courant reliée à un
voltmètre par deux résistances :math:`r` négligeables devant l'impédance
interne du voltmètre. La tension mesurée à courant fixé est affichée
directement en valeur de résistance.

.. list-table::
   :class: borderless

   * - .. figure:: ../figures/tp_ohm_2fils.png
          :width: 100%

          Mesure en 2 fils.
     - .. figure:: ../figures/tp_ohm_4fils.png
          :width: 100%

          Mesure en 4 fils.

Repérez les quatre bornes correspondant à la sortie de la source de
courant et à l'entrée du voltmètre, puis mesurez la résistance
:math:`R_x` de valeur nominale 100 Ω. Montrez que l'ohmmètre affiche :

- :math:`R_x + 2R_f` en 2 fils (fils de résistance :math:`R_f`) ;
- :math:`R_x` en 4 fils.

Faites la démonstration avec des fils de mesure de 1 m, pour avoir une
résistance de fil suffisante. Comment s'affranchir de la résistance des
fils sans recourir à la méthode 4 fils ?

2 · Source de tension continue réglable
---------------------------------------

1. Affichez une alimentation d'environ 10 V. Mesurez précisément cette
   tension et calculez l'incertitude expérimentale.

2. Prenez deux résistances :math:`R_1 = 1\ \text{k}\Omega` et
   :math:`R_2 = 10\ \text{k}\Omega`. Mesurez-les précisément et donnez les
   incertitudes de mesure. Discutez la différence entre votre incertitude
   et celle indiquée par le code des couleurs (ici 5 %).

3. Avec la source de 10 V et les résistances :math:`R_1` et :math:`R_2`,
   réalisez une source de tension continue (pont diviseur, figure
   ci-dessous). Mesurez la tension obtenue et calculez son incertitude.
   Comparez à la valeur théorique, en incluant l'incertitude calculée sur
   celle-ci.

4. On veut obtenir une tension continue de 1 V, aussi précise que
   possible. Montrez que c'est possible avec :math:`R_1`, :math:`R_2` et
   une résistance variable de réglage :math:`R_{aj}`. Où placez-vous cette
   résistance dans le montage ? Calculez sa valeur, réalisez le montage et
   mesurez la tension de sortie :math:`V`.

.. figure:: ../figures/tp1_diviseur.png
   :width: 35%

   Pont diviseur. La place de la résistance d'ajustage :math:`R_{aj}` est à
   déterminer.
