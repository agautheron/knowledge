TP1 · Initiation
================

.. admonition:: Objectifs
   :class: objectives

   - (Re)prendre en main les instruments utilisés dans les TP suivants :
     alimentation stabilisée, générateur basse fréquence, oscilloscope,
     multimètre.
   - Utiliser la platine de câblage, des composants passifs (résistances,
     diodes) et un composant actif (circuit 7400, avec sa notice).
   - Câbler une porte logique et vérifier sa table de vérité.

1 · Alimentation stabilisée
---------------------------

1. À quoi sert une alimentation stabilisée ?
2. Les grandeurs délivrées sont-elles continues ou alternatives ?
3. Réglez l'appareil pour qu'il délivre deux tensions symétriques +5 V et
   −5 V, référencées par rapport à la terre.
4. Câblez un pont diviseur : une résistance :math:`R_1 = 10\ \text{k}\Omega`
   en série avec une résistance :math:`R_2 = 4{,}3\ \text{k}\Omega`. Reliez
   les bornes du pont aux bornes de l'alimentation.
5. Mesurez la tension entre le milieu du pont et le point milieu de
   l'alimentation.
6. Retrouvez ce résultat par le calcul.

2 · Générateur basse fréquence (GBF)
------------------------------------

1. À quoi sert un GBF ? Quels types de fonctions génère-t-il ?
2. Réglez le signal de sortie : sinusoïde de fréquence 1 kHz, amplitude
   2 V crête à crête, tension de décalage (*offset*) de −1 V. Vérifiez ces
   paramètres au multimètre.
3. Quelle est l'impédance de sortie du GBF ? Calculez le courant et la
   tension du circuit formé par le GBF branché sur une charge résistive de
   10 Ω. Déduisez-en la puissance dissipée dans le GBF et dans la
   résistance. Concluez.

3 · Oscilloscope numérique
--------------------------

1. À quoi sert un oscilloscope ? Quel est son principe de fonctionnement ?
   Quelle est l'impédance d'entrée de l'oscilloscope que vous utilisez ?
2. Réglez le GBF : créneaux symétriques de fréquence 10 kHz, amplitude
   500 mV, tension de décalage 100 mV. Observez le signal en mode AC puis en
   mode DC. À quoi correspondent ces modes ? Quelle base de temps est la
   plus judicieuse pour observer le signal ?
3. Repérez la fonction de déclenchement (*trigger*) de l'oscilloscope et
   expliquez son fonctionnement.

4 · Diode électroluminescente (LED)
-----------------------------------

1. Installez le bloc d'interrupteurs sur la platine de façon que les
   interrupteurs fonctionnent indépendamment. Déterminez l'état ouvert ou
   fermé des interrupteurs selon la position haute ou basse des leviers.
2. Mettez en série une résistance de 500 Ω, un interrupteur et une LED.
   Polarisez l'ensemble sous 2 V. La résistance est-elle nécessaire ?
   Pourquoi ?
3. Que se passe-t-il si l'on inverse les bornes de la diode ? Pourquoi ?

5 · Circuit intégré SN7400
--------------------------

1. À quoi sert ce composant ? De combien d'éléments identiques est-il
   constitué ?

   .. note::

      L'encoche du boîtier fait correspondre sans ambiguïté le composant et
      le schéma de la notice, sur lequel les broches sont numérotées.

2. Faut-il alimenter ce composant ? Sous quelle tension ? Repérez les
   broches correspondantes.
3. Quelle tension d'alimentation maximale ne faut-il pas dépasser ?
4. Quelles sont les tensions de sortie standard pour les états haut et
   bas ?
5. Quelle tension d'entrée minimale (respectivement maximale) faut-il
   appliquer pour placer une entrée à l'état haut (respectivement bas) ?
6. Câblez les deux entrées d'un des éléments du composant de façon à
   pouvoir les placer facilement à l'état haut ou bas. Utilisez pour cela le
   bloc d'interrupteurs associé à une résistance d'environ 100 Ω (figure
   ci-dessous). Une entrée non connectée n'est ni à l'état haut ni à l'état
   bas. Câblez aussi la sortie sur une LED protégée par une résistance
   d'au moins 100 Ω pour observer son état.

   .. figure:: ../figures/tp1_entree.png
      :width: 25%

      Commande d'une entrée A par un interrupteur et une résistance.

7. Établissez la table de vérité de l'élément câblé.
8. Réalisez une porte NON, une porte ET (AND), une porte NON-OU (NOR) et une
   porte OU exclusif (XOR). Vérifiez leurs tables de vérité.
