Séance 1 · Prise en main d'Octave
=================================

.. admonition:: Objectifs
   :class: objectives

   - Découvrir l'environnement Octave et ses différentes fenêtres.
   - Utiliser les commandes de base : calculs, variables, vecteurs,
     figures.
   - Écrire un premier programme (script) bien structuré et commenté.
   - Lire et caractériser un signal sonore au format ``.wav``.

1 · Environnement de travail
----------------------------

a) Connectez-vous sur une station de travail.
b) Démarrez Octave.
c) Repérez le répertoire où stocker vos fichiers.
d) Identifiez les différentes fenêtres de l'environnement Octave. En fin de
   TP, vous devrez avoir retenu le rôle et l'intérêt de chacune.

2 · Commandes de base
---------------------

La commande la plus importante est ``help`` : elle vous servira
régulièrement. Répondez aux questions suivantes avec Octave.

Calculs élémentaires
~~~~~~~~~~~~~~~~~~~~

Octave s'utilise d'abord comme une simple calculatrice.

- Tapez ``help sqrt`` dans la fenêtre de commande. Une telle aide existe
  pour toutes les fonctions Octave ; une aide en ligne plus complète donne
  aussi des exemples.
- Calculez :math:`\sqrt{10}` et vérifiez que
  :math:`\left(\sqrt{10}\right)^2 = 10` (fonction ``sqrt``).
- Affichez ``j`` et vérifiez que :math:`j^2 = -1` (fonction ``^`` ; ``i``
  donne le même résultat).
- Calculez :math:`\cos(\pi/2)`, :math:`\sin(\pi/2)` et
  :math:`\exp(j\pi/2)` (constante ``pi``).

« Nettoyage » de l'environnement
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Effacez toutes les variables créées : ``clear all``.
- Effacez l'affichage de la fenêtre de commande : ``clc``.
- Fermez les fenêtres de figures : ``close all``.

Création de variables
~~~~~~~~~~~~~~~~~~~~~

Pour créer une variable, il suffit d'écrire ``nom_de_la_variable = valeur``.

.. warning::

   Les noms de variables doivent être différents des noms de fonctions
   Octave.

- Saisissez et exécutez les lignes suivantes, en notant l'effet du
  ``;`` :

  .. code-block:: matlab

     a = 3
     b = -1;
     maVariable = 3*cos(pi/3);

- Calculez :math:`x = (1 + 3i)(2 + 2i)(3 + i)`.
- Déduisez-en son module, noté ``mod`` (fonction ``abs``).
- Déduisez-en son argument en degrés, noté ``ang`` (fonction ``angle``).

Création de vecteurs
~~~~~~~~~~~~~~~~~~~~

- Saisissez et exécutez les lignes suivantes, en notant l'effet du
  ``;`` :

  .. code-block:: matlab

     v1 = [5 ; 6 ; -3 ; 2];
     v2 = [5 6 -3 2];
     v3 = [5 , 6 , -3 , 2];

- À l'aide de l'espace de travail (*workspace*), identifiez les vecteurs
  ligne et les vecteurs colonne. Retenez la syntaxe de chaque cas.

3 · Programmes Octave
---------------------

Plutôt que de saisir les commandes une à une dans la fenêtre de commande,
on les écrit dans un fichier texte d'extension ``.m``, appelé *script*,
qu'Octave exécute.

Un premier exemple
~~~~~~~~~~~~~~~~~~

Le programme ci-dessous est correctement écrit : inspirez-vous de sa forme,
avec ses nombreux commentaires et la séparation en parties. Sans le
recopier ni l'exécuter, en le lisant seulement, déduisez-en les
différentes fonctions réalisées.

.. only:: lang_fr

   .. code-block:: matlab

      %% --- Travaux pratiques de traitement du signal ---%
      %
      % Exemple rappelant les grandes lignes
      % pour structurer correctement un programme Octave/Matlab
      %_____________________________________________________

      %% --- Démarrer avec un environnement "propre"
      clear all; % effacer toutes les variables de l'espace de travail (workspace)
      close all; % fermer toutes les figures ouvertes
      clc;       % nettoyer la fenêtre de commande (command window)

      %% --- Quelques recommandations à travers un exemple simple
      a = [0:1:99]    % à éviter (voir suite)

      N = 100;        % utiliser un paramètre facile à modifier

      a = [0:1:N-1]   % ajouter un ";" pour ne pas afficher les valeurs en
      a = [0:1:N-1];  % ligne de commande et surcharger l'exécution du programme

      %% --- Quelques fonctions utiles pour les graphiques
      figure(1); plot(a)

      grid;
      title('Un exemple illustrant les recommandations à suivre')
      xlabel('sans abscisse spécifiée dans plot, indice de 1 à length(a)')
      ylabel('vecteur a')

      % Observer les différences avec les options qui suivent
      % Choisir l'option adéquate selon les cas
      figure(2); stem(a)

      figure(3);
      subplot(211); plot(a)
      subplot(212); plot(a, 'rx')

      %% --- COMMENTER et STRUCTURER les programmes !!

.. only:: lang_en

   .. code-block:: matlab

      %% --- Signal processing lab sessions ---%
      %
      % Example recalling the main rules
      % to structure an Octave/Matlab program correctly
      %_____________________________________________________

      %% --- Start with a "clean" environment
      clear all; % clear all the variables of the workspace
      close all; % close all open figures
      clc;       % clear the command window

      %% --- A few recommendations through a simple example
      a = [0:1:99]    % to avoid (see below)

      N = 100;        % use a parameter that is easy to change

      a = [0:1:N-1]   % add a ";" so as not to display the values in the
      a = [0:1:N-1];  % command window and slow down the program

      %% --- A few useful functions for plots
      figure(1); plot(a)

      grid;
      title('An example illustrating the recommendations')
      xlabel('no x values given to plot, index from 1 to length(a)')
      ylabel('vector a')

      % Observe the differences with the following options
      % Choose the suitable option for each case
      figure(2); stem(a)

      figure(3);
      subplot(211); plot(a)
      subplot(212); plot(a, 'rx')

      %% --- COMMENT and STRUCTURE your programs !!

Premier programme et vecteurs
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Créez un script ``TP1question3b.m`` et repérez le répertoire où il est
créé. Le programme s'y écrit sous forme de lignes de code, exécutées
séquentiellement (de haut en bas, de gauche à droite).

.. note::

   - Exécutez le programme à tout moment pour vérifier qu'il fonctionne
     comme prévu : complétez-le en le testant au fur et à mesure.
   - Les erreurs de syntaxe sont signalées dans la fenêtre de commande :
     vérifiez-la après chaque exécution.
   - Le cas échéant, corrigez les erreurs et relancez le programme.

Écrivez les instructions qui répondent aux questions suivantes, en
commençant par « nettoyer » l'environnement.

*Calculs avec les vecteurs*

- Construisez le vecteur ligne ``v`` des nombres entiers pairs de 1 à 20
  (opérateur ``:``).
- Utilisez ``v`` pour calculer la racine carrée des nombres pairs de 1
  à 20.
- Ajoutez 1 à chaque élément de ``v`` et enregistrez le résultat dans un
  vecteur ``w``.
- Calculez le vecteur ``u`` des éléments de ``v`` au carré (opérateur
  ``.^``).
- Calculez le vecteur ``prod`` des éléments de ``v`` et de ``w`` multipliés
  terme à terme (opérateur ``.*``).

Vérifiez les résultats au fur et à mesure, notamment avec l'espace de
travail : un double-clic sur une variable l'affiche.

*Vecteur ligne et vecteur colonne*

- Transformez le vecteur ligne ``v`` en vecteur colonne (opérateur
  ``.'``).
- L'opérateur ``'`` (sans le point) fait la même opération en conjuguant
  les valeurs complexes. Pour le vérifier, créez le vecteur colonne ``A`` de
  valeurs :math:`1 + i`, :math:`5`, :math:`3 - i`, puis calculez et
  comparez ``B = A'`` et ``C = A.'``.

*Affichage graphique*

- Tracez le vecteur ``v`` (fonction ``plot``). Remarquez l'abscisse par
  défaut.
- Dans une autre figure (fonction ``figure``), tracez ``w`` (ordonnée) en
  fonction de ``v`` (abscisse).
- Ajoutez un titre et la signification de l'abscisse et de l'ordonnée
  (fonctions ``title``, ``xlabel``, ``ylabel``).
- Dans une autre figure, tracez ``w`` et ``u`` en fonction de ``v`` :
  distinguez les courbes par deux couleurs, affichez un symbole sur chaque
  point et ajoutez la légende (fonction ``legend``).

4 · Lecture et caractérisation d'un signal sonore ``.wav``
-----------------------------------------------------------

Créez un nouveau script et placez le fichier ``song335.wav`` dans le même
répertoire de travail. Écrivez un programme qui :

- nettoie l'environnement de travail ;
- à l'aide des commandes ``audioread`` et ``audioinfo`` :

  - génère le vecteur :math:`s` des valeurs du signal enregistré ;
  - indique s'il s'agit d'un vecteur ligne ou colonne ;
  - donne la fréquence d'échantillonnage :math:`F_e` ;
  - donne la période d'échantillonnage :math:`T_e` ;
  - donne le nombre de bits de quantification :math:`N_q` ;
  - donne le nombre total de points :math:`N` ;
  - donne la durée :math:`D` du signal.

.. admonition:: Aide : lire un fichier ``.wav``

   Pour un fichier ``nom_fichier.wav``, ``audioread`` donne le vecteur des
   valeurs ``x`` et la fréquence d'échantillonnage ``FS`` :

   .. code-block:: matlab

      [x, FS] = audioread('nom_fichier.wav');

   ``audioinfo`` donne d'autres informations :

   .. code-block:: matlab

      info = audioinfo('nom_fichier.wav');
      NBITS = info.BitsPerSample;  % bits / quantification
      T = info.Duration;           % s
      NECH = info.TotalSamples;    % N

   Consultez l'aide d'Octave pour plus de détails.

Complétez (et exécutez) le programme au fur et à mesure :

- Représentez :math:`s` en fonction du temps :math:`t`, sur une figure
  avec un titre, en indiquant que l'abscisse est le temps.
- D'après cette représentation, que pouvez-vous dire du signal
  ``song335`` ?

Pour aller plus loin
~~~~~~~~~~~~~~~~~~~~

- Extrayez de :math:`s` un signal ``s2``, égal à :math:`s` pendant les deux
  premières secondes.
- Extrayez de :math:`s` un signal ``s3`` de 1000 échantillons, à partir de
  l'échantillon 10.
- Représentez :math:`s`, ``s2`` et ``s3`` en fonction du temps, chacun dans
  un graphe, les trois graphes sur une même figure (fonction
  ``subplot``).
