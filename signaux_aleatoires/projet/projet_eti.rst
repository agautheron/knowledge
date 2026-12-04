Projet ETI · Chaîne de transmission numérique
=============================================

.. admonition:: Organisation
   :class: objectives

   - En binôme, **6 séances**, en Python.
   - Livrables : un notebook (à partir d'un modèle fourni) et une
     restitution orale au format imposé.

Contexte
--------

Le projet consiste à étudier une **chaîne de transmission numérique
complète** pour un signal choisi parmi quatre contextes :

1. **implantation d'énergies renouvelables** : transmission de mesures de
   vitesse du vent par liaison satellite ;
2. **surveillance EEG à distance** : transmission d'un signal
   d'électroencéphalographie par WiFi ;
3. **enregistrement de concert** : amélioration de la qualité audio d'un
   enregistrement transmis par câble ;
4. **robot autonome d'entretien de jardin** (preuve de concept) :
   transmission de données de capteurs environnementaux par Bluetooth.

Déroulement
-----------

Les séances suivent la chaîne de traitement, de l'émetteur au récepteur :

.. list-table::
   :header-rows: 1
   :widths: 10 35 55

   * - Séance
     - Étape
     - Notions mobilisées
   * - 1
     - Binarisation et modulation
     - codage binaire du signal, modulation par déplacement de fréquence
       (FSK)
   * - 2
     - Caractérisation statistique du bruit de transmission
     - estimation de la DDP par histogramme normalisé, in silico puis in
       situ ; compromis biais/variance (chapitre 3)
   * - 3
     - Caractérisation spectrale du bruit
     - estimateurs simple, moyenné et de Welch de la DSP (chapitre 3)
   * - 4
     - Détection et décodage
     - transmission par le canal ; deux filtres adaptés (un par fréquence
       de la FSK), comparaison de leurs sorties, taux d'erreur binaire,
       décodage du signal reçu (chapitre 4)
   * - 5
     - Prédiction linéaire
     - estimation de l'autocorrélation, identification d'un modèle
       autorégressif AR(:math:`M`) par résolution d'un système de Toeplitz
       (filtre de Wiener), puissance de l'erreur, prédiction et restauration
       par filtrage causal/anticausal
   * - 6
     - Synthèse
     - préparation des livrables et de la restitution

.. admonition:: Questions directrices

   - Comment binariser le signal choisi, et quels paramètres de modulation
     (amplitude, fréquences :math:`\nu_0` et :math:`\nu_1`, durée d'un
     symbole) retenir ?
   - Quelles sont la loi, la nature spectrale et la puissance du bruit du
     canal de transmission ?
   - Comment le taux d'erreur de détection évolue-t-il avec le niveau de
     bruit ?
   - Quel ordre :math:`M` du modèle AR choisir pour la prédiction ?
