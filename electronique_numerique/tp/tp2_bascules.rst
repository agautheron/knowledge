TP2 · Bascules RS et D
======================

.. admonition:: Objectifs
   :class: objectives

   - Câbler une bascule RS asynchrone et vérifier sa table de vérité.
   - Ajouter une entrée d'horloge, puis obtenir une bascule D.
   - Réaliser une bascule D maître-esclave synchrone et identifier le front
     actif.

1 · Bascule RS asynchrone
-------------------------

.. figure:: ../figures/tp2_bascule_rs.png
   :width: 50%

   Bascule RS réalisée avec des portes NAND.

1. Rappelez l'expression algébrique et la table de vérité de la bascule RS
   asynchrone.
2. Câblez la bascule RS et vérifiez sa table de vérité. Commandez les
   entrées avec un bloc d'interrupteurs, et visualisez l'état des sorties
   :math:`Q` et :math:`Q'` avec des LED protégées par des résistances d'au
   moins 100 Ω.

2 · Bascule RSH
---------------

1. Proposez un montage qui ajoute une entrée d'horloge :math:`H`.
2. Câblez cette bascule et vérifiez son fonctionnement pour :math:`H = 0` et
   :math:`H = 1`. Utilisez pour l'horloge un créneau de 0 à 4 V, de
   fréquence inférieure à 0,5 Hz.
3. Pourquoi cette bascule n'est-elle pas, à strictement parler, une bascule
   synchrone ?
4. Modifiez le montage pour obtenir une bascule D. Vérifiez sa table de
   vérité.

3 · Bascule D maître-esclave
----------------------------

On réalise maintenant une bascule D maître-esclave synchrone avec le
composant SN74LS75N, qui contient quatre bascules D asynchrones (verrous).
Ces bascules ont une entrée de validation (*enable*, notée C) qui sert ici
d'entrée d'horloge. Le schéma de principe est le suivant :

.. figure:: ../figures/tp2_maitre_esclave.png
   :width: 60%

   Bascule D maître-esclave : le verrou 1 (maître) reçoit l'horloge
   inversée, le verrou 2 (esclave) l'horloge directe.

1. Rappelez le principe de fonctionnement d'une bascule synchrone.
2. Câblez cette bascule maître-esclave.
3. Vérifiez son fonctionnement en observant, avec des LED protégées,
   l'état des sorties :math:`Q` du maître et de l'esclave. Sur quel front
   (montant ou descendant) le changement d'état a-t-il lieu ?
4. Modifiez le câblage pour que le changement d'état se produise sur le
   front opposé.
