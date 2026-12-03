TP3 · Compteur et afficheur
===========================

.. admonition:: Objectifs
   :class: objectives

   - Mettre en œuvre un compteur asynchrone et en faire un compteur
     modulo 10.
   - Afficher le comptage en binaire sur 4 LED, puis en décimal sur un
     afficheur 7 segments par l'intermédiaire d'un décodeur BCD (*Binary
     Coded Decimal*).

1 · Étude du compteur asynchrone double 4 bits
----------------------------------------------

1. Le compteur asynchrone utilisé est le SN74LS393N : un compteur double,
   formé de deux compteurs 4 bits. À l'aide de la notice, repérez les
   broches des entrées d'horloge et des 4 bits de sortie de chaque
   compteur.
2. C'est un compteur modulo :math:`n`. Rappelez le sens du terme « modulo »
   et donnez la valeur de :math:`n` pour ce compteur.
3. D'après la notice, quelle est la tension d'alimentation recommandée ?
   Quelles broches faut-il connecter pour alimenter correctement le
   composant ?
4. Quels niveaux limites haut et bas faut-il appliquer sur l'entrée
   d'horloge pour que le composant fonctionne correctement ? Quelle valeur
   ne doit-elle surtout pas dépasser ?
5. Quel est le rôle de l'entrée CLR ? Comment la câbler pour que le
   compteur fonctionne ?

2 · Câblage du compteur
-----------------------

1. Câblez le composant (alimentation, entrée CLR) et appliquez sur l'entrée
   1CKA un créneau de 1 kHz et de 3 V crête. Observez à l'oscilloscope
   l'entrée d'horloge et successivement les sorties :math:`Q_A` à
   :math:`Q_D`.

   .. tip::

      Pour afficher en même temps l'horloge et une sortie :math:`Q` du
      compteur, réglez le déclenchement (*trigger*) de l'oscilloscope sur la
      voie de la sortie :math:`Q`.

   Les signaux obtenus sont-ils conformes à ce que vous attendiez ?

2. Réduisez la fréquence d'horloge à environ 1 Hz et placez sur les 4
   sorties du compteur des LED protégées par des résistances d'environ
   500 Ω, pour visualiser le nombre binaire en sortie. Vérifiez le
   fonctionnement.
3. Réalisez maintenant un compteur modulo 10. Quelle entrée du compteur
   utilisez-vous ? Quelle combinaison binaire doit déclencher la remise à
   zéro ? Codez la fonction correspondante avec des portes NAND (composant
   SN7400) et modifiez le montage. Vérifiez le fonctionnement.

3 · Décodeur binaire-décimal
----------------------------

1. Le décodeur BCD utilisé est le SN74LS47N. À l'aide du schéma de la
   première page de sa documentation, repérez les broches des 7 sorties et
   des 4 entrées binaires.
2. Reliez les sorties :math:`Q_A`, :math:`Q_B`, :math:`Q_C` et :math:`Q_D`
   du compteur aux entrées A, B, C et D du décodeur.

   .. note::

      Les entrées 3, 4 et 5 ne servent pas ici. Non connectées, elles sont
      par défaut à l'état haut, donc inactives.

3. Repérez les broches d'alimentation du composant et déterminez sa tension
   d'alimentation.
4. Consultez la page de la notice qui donne le schéma d'une sortie. Le
   transistor de sortie n'a pas de liaison entre son collecteur et
   :math:`V_{CC}` (sortie à collecteur ouvert). Pour qu'il fonctionne,
   reliez chaque sortie du décodeur à :math:`V_{CC}` par une résistance de
   rappel (*pull-up*) d'environ 2,2 kΩ.

4 · Afficheur 7 segments
------------------------

1. L'afficheur (SA10-11EWA) est un composant passif : 7 LED disposées en
   segments pour représenter les chiffres décimaux. D'après la notice,
   est-il à anode commune ou à cathode commune ? À quel potentiel
   devez-vous donc relier l'une des trois broches communes (3, 6 et 14) ?
2. Repérez le schéma de votre afficheur et établissez la correspondance
   entre numéro de broche et segment. Reliez soigneusement chaque sortie du
   décodeur à la broche correspondante de l'afficheur. Vérifiez l'affichage
   des chiffres fournis par le compteur.

   .. tip::

      Si le montage ne fonctionne pas, l'entrée LT (*lamp test*) du
      décodeur force l'allumage de tous les segments : elle aide à
      localiser la panne.
