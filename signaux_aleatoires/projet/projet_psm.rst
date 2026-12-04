Projet PSM · Détection d'oscillations de faible amplitude
=========================================================

.. admonition:: Organisation
   :class: objectives

   - En binôme, **4 séances de 4 heures**, en Python.
   - Évaluation : un **QCM**, bonifiable par une évaluation par les pairs,
     et une **restitution orale de 10 minutes** au format imposé (une
     diapositive de contexte, une diapositive de synthèse sous forme de
     carte mentale, une ou deux diapositives par étape de la chaîne de
     traitement).
   - Le recours à des ressources externes (internet, outils d'intelligence
     artificielle) est autorisé, mais tout emprunt doit être identifié et
     référencé. L'évaluation porte sur la compréhension des notions et du
     code.

Contexte
--------

L'interféromètre Virgo, en Italie, détecte les ondes gravitationnelles :
deux bras perpendiculaires de 3 km, équipés de miroirs et de lasers,
mesurent des variations de distance infimes. Le passage d'une onde déforme
l'espace-temps et décale les franges d'interférence.

Le projet consiste à **caractériser le bruit du circuit électronique de
conditionnement** de la photodiode, puis à proposer une **méthode robuste
de détection** d'oscillations de très faible amplitude. Une maquette
électronique imite le signal de la photodiode et son conditionnement ; le
signal est acquis par une carte Nucleo STM32-F401RE sous MicroPython.

La chaîne de traitement comprend trois étapes : conditionnement (qui ajoute
le bruit), caractérisation de ce bruit, puis détection du signal utile.

Méthodologie
------------

Chaque étape suit la même démarche :

- **validation in silico** sur un canal de test synthétique dont toutes
  les caractéristiques théoriques sont connues ;
- **étude des hyperparamètres** de l'estimateur, en les faisant varier un à
  un et en comparant le résultat à la valeur théorique ;
- **analyse in situ** sur le circuit réel, pour lequel on n'a plus accès
  aux valeurs théoriques.

Les fonctions sont mises au point dans un notebook, puis intégrées dans un
script d'acquisition et d'affichage temps réel.

Étape 1 · Acquisition et estimation de la DDP
---------------------------------------------

.. rubric:: Objectifs

- acquérir un signal avec une carte Nucleo et y flasher un programme ;
- mettre en œuvre l'histogramme normalisé comme estimateur de la DDP ;
- étudier l'influence de ses hyperparamètres sur le biais et la variance ;
- caractériser statistiquement le bruit du circuit conditionneur.

.. rubric:: Étude théorique

On dispose de :math:`n` échantillons d'une réalisation de :math:`X`. Pour
chaque classe de centre :math:`c_i` et de largeur :math:`\Delta`, on compte
l'effectif :math:`n_i` des échantillons qui y tombent.

1. Calculer la probabilité que :math:`X` appartienne à la classe
   :math:`c_i`, en fonction de :math:`f_X(c_i)` et de :math:`\Delta`.
2. L'effectif est une variable aléatoire :math:`N_i`. Identifier sa loi (on
   pourra s'aider de la loi binomiale), son espérance et sa variance.
3. En déduire le biais et la variance de l'estimateur
   :math:`H_i = N_i/(n\Delta)`.
4. Étudier la précision d'estimation
   :math:`\varepsilon^2 = V(H_i)/\mathbb{E}(H_i)^2` et en déduire, si elle
   existe, la largeur :math:`\Delta` réalisant le meilleur compromis
   biais/variance.

.. rubric:: Analyse in silico

- Écrire une fonction ``histo(x, N=None, M=None)`` qui renvoie
  l'histogramme normalisé, les centres des classes et la largeur
  :math:`\Delta`, en choisissant le :math:`\Delta` optimal si le nombre de
  classes :math:`M` n'est pas imposé.
- Tracer l'estimation, la DDP théorique du canal de test et l'intervalle de
  précision.
- Étudier l'influence du nombre d'échantillons :math:`N` (à :math:`M` fixé),
  puis du nombre de classes :math:`M` (à :math:`N` fixé), et résumer dans un
  tableau biais/variance.
- Quelle propriété du signal, fondamentale mais difficile à vérifier, cette
  étude met-elle en évidence ? Quelle expérience faudrait-il mener pour
  mesurer rigoureusement biais et variance ?

.. rubric:: Analyse in situ

Caractériser le bruit du circuit conditionneur : forme de la densité,
moments, puissance.

Étape 2 · Estimation de la DSP
------------------------------

.. rubric:: Objectifs

- mettre en œuvre les estimateurs spectraux simple, moyenné et de Welch ;
- étudier l'influence de leurs hyperparamètres ;
- choisir le meilleur estimateur et caractériser spectralement le bruit.

.. rubric:: Analyse in silico

Pour chaque estimateur, écrire une fonction renvoyant la DSP estimée sur
l'axe des fréquences réduites, puis la comparer à la DSP théorique et à la
DSP théorique biaisée (convoluée par le spectre de la fenêtre).

- **Estimateur simple** : donner sa résolution spectrale, puis étudier
  l'effet du nombre d'échantillons :math:`N`, de la position de la séquence
  analysée et du nombre de points de TF.
- **Estimateur moyenné** (à l'aide de ``scipy.signal.welch``) : donner sa
  résolution, étudier l'effet de la taille :math:`M` des segments à
  :math:`N` fixé, puis choisir une taille :math:`M^*` donnant un biais
  acceptable jusqu'à −30 dB et mesurer la variabilité de l'estimation.
- **Estimateur de Welch** : à :math:`M^*` fixé, étudier l'effet du taux de
  recouvrement (25 %, 50 %, 75 %) et du choix de la fenêtre (largeur du lobe
  principal, niveau et décroissance des lobes secondaires). Quel serait le
  profil d'une fenêtre idéale ?

Conclure sur le paramétrage donnant les résultats les plus satisfaisants.

.. rubric:: Analyse in situ

Avec l'estimateur retenu, déterminer la bande passante, la nature et la
puissance moyenne du bruit du circuit. Comparer à la FFT de l'oscilloscope :
quelle estimation est la plus précise, et pourquoi ? Quel composant est à
l'origine du bruit prédominant ?

Étape 3 · Détection d'un signal noyé dans le bruit
--------------------------------------------------

.. rubric:: Objectifs

- comprendre et implémenter un filtre adapté pour la détection ;
- distinguer filtrage adapté et filtrage optimal ;
- mesurer les performances de détection en fonction du niveau de bruit.

.. rubric:: Étude théorique

1. Donner le schéma de principe de la détection et la réponse
   impulsionnelle du filtre adapté. Que doit-on obtenir en sortie ?
2. Quel effet la détection a-t-elle sur le signal reçu ?
3. Quel critère quantifie la qualité d'un signal bruité ? De quelle
   caractéristique du bruit dépend-il ?
4. Exprimer ce critère avant filtrage, en fonction de l'amplitude du signal
   utile et de la DSP du bruit, puis après filtrage.

.. rubric:: Mise en œuvre

- Implémenter le filtre adapté et comparer sa sortie à un seuil au centre de
  chaque période du signal utile, pour décider de la présence ou non d'une
  oscillation.
- Faire varier le niveau de bruit du circuit (interrupteurs de la carte) et
  mesurer le taux d'erreur de détection pour chaque configuration.
- Résumer le taux d'erreur en fonction du SNR. Ces résultats sont-ils
  cohérents avec le cours ?
