Examen de TP
============

.. admonition:: Objectifs
   :class: objectives

   - Écrire les commandes Octave de base sans aide extérieure.
   - Lire un spectre : fréquences présentes, fréquence d'échantillonnage,
     résolution fréquentielle.
   - Relier convolution en temps et produit en fréquence.

Deux sujets de même structure ont été proposés (examen de TP de décembre
2021). Les réponses se font directement sur le sujet.

Sujet 1
---------

Partie 1 · Compléter un script Octave
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Complétez le script ci-dessous : écrivez la commande Octave demandée par
chaque commentaire, et répondez aux questions posées dans les
commentaires.

.. only:: lang_fr

   .. code-block:: matlab

      %% 1. Nettoyage de l'environnement de travail
      % effacer les variables de l'espace de travail (workspace)
      % fermer toutes les figures ouvertes
      % nettoyer la fenêtre de commande (command window)

      %% 2. Création de vecteurs
      % créer un vecteur ligne nommé vec1 égal à [3 7 4 1]
      % transformer vec1 en vecteur colonne et l'assigner à vec2
      % créer un vecteur vec3 qui contient la suite [0, 2, 4, 6, 8, ..., 100]

      % Question a) : à quoi sert le signe « ; » à la fin de chaque commande ?
      % Question b) : peut-on nommer une variable « vec 3 » sous Octave ? Pourquoi ?

      %% 3. Simulation d'un signal sinusoïdal
      % définir la fréquence du signal, nommée F, égale à 200 Hz
      % définir l'amplitude du signal, nommée A, égale à 3
      % définir la phase du signal, nommée phi, égale à 30°
      % définir la fréquence d'échantillonnage Fe de votre choix

      % Question c) : comment avez-vous choisi Fe (selon quelle contrainte) ?

      % définir le nombre d'échantillons N égal à 500
      % créer un vecteur temps en secondes nommé t
      % créer un vecteur signal nommé s

      %% 4. Affichage du signal simulé en fonction du temps
      % ouvrir la fenêtre de figure numérotée 1
      % afficher le signal
      % ajouter un titre
      % ajouter une légende à l'axe des abscisses
      % ajouter une légende à l'axe des ordonnées

      %% 5. Étude du spectre du signal simulé
      % (choisissez vous-même des noms de variables pertinents)
      % calculer la transformée de Fourier (TF) du signal
      % calculer le module de la TF
      % créer l'abscisse de la représentation en fréquence
      % ouvrir la fenêtre de figure numérotée 3
      % afficher le module de la TF
      % ajouter un titre
      % ajouter une légende à chaque axe

      % Question d) : pourquoi affiche-t-on le module de la TF et pas la TF elle-même ?

      %% 6. Lecture du fichier 'song123.wav', enregistré dans le même dossier que ce script
      % obtenir le vecteur signal et la fréquence d'échantillonnage du fichier

.. only:: lang_en

   .. code-block:: matlab

      %% 1. Clean the working environment
      % clear the variables of the workspace
      % close all open figures
      % clear the command window

      %% 2. Creating vectors
      % create a row vector named vec1 equal to [3 7 4 1]
      % turn vec1 into a column vector and assign it to vec2
      % create a vector vec3 that contains the sequence [0, 2, 4, 6, 8, ..., 100]

      % Question a): what is the ";" at the end of each command for?
      % Question b): can a variable be named "vec 3" in Octave? Why?

      %% 3. Simulating a sine signal
      % define the signal frequency, named F, equal to 200 Hz
      % define the signal amplitude, named A, equal to 3
      % define the signal phase, named phi, equal to 30°
      % define a sampling frequency Fe of your choice

      % Question c): how did you choose Fe (according to which constraint)?

      % define the number of samples N equal to 500
      % create a time vector in seconds named t
      % create a signal vector named s

      %% 4. Plotting the simulated signal versus time
      % open the figure window numbered 1
      % plot the signal
      % add a title
      % add a label to the x axis
      % add a label to the y axis

      %% 5. Spectrum of the simulated signal
      % (choose relevant variable names yourself)
      % compute the Fourier transform (FT) of the signal
      % compute the modulus of the FT
      % create the frequency axis
      % open the figure window numbered 3
      % plot the modulus of the FT
      % add a title
      % add a label to each axis

      % Question d): why do we plot the modulus of the FT and not the FT itself?

      %% 6. Reading the file 'song123.wav', saved in the same folder as this script
      % get the signal vector and the sampling frequency of the file

Partie 2 · « Qui » se cache derrière ce spectre ?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Le code détaillé n'est pas demandé, mais justifiez vos réponses. La
figure ci-dessous montre le module de la transformée de Fourier d'un
unique signal temporel :math:`s_1(t)`.

.. figure:: ../figures/examen1_s1.png
   :width: 50%

   Module de la TFD de :math:`s_1(t)`.

1. Quelles fréquences (physiques) le signal contient-il ?
2. Quelle est la fréquence d'échantillonnage de :math:`s_1(t)` ?
3. Quel est le pas fréquentiel :math:`\Delta f` du signal échantillonné
   :math:`s_1(t)` ?

**Question bonus.** La figure de gauche ci-dessous montre le module de la
transformée de Fourier d'un unique signal temporel :math:`s_2(t)`. On
définit :math:`s_3(t) = s_1(t) * s_2(t)`, où :math:`*` est la convolution.
Complétez la figure de droite avec le module de la transformée de Fourier
de :math:`s_3(t)`.

.. figure:: ../figures/examen1_s2_s3.png
   :width: 90%

   À gauche, module de la TFD de :math:`s_2(t)` ; à droite, axes à
   compléter pour :math:`s_3(t)`.

Sujet 2
---------

Partie 1 · Compléter un script Octave
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Complétez le script ci-dessous : écrivez la commande Octave demandée par
chaque commentaire, et répondez aux questions posées dans les
commentaires.

.. only:: lang_fr

   .. code-block:: matlab

      %% 1. Nettoyage de l'environnement de travail
      % effacer les variables de l'espace de travail (workspace)
      % fermer toutes les figures ouvertes
      % nettoyer la fenêtre de commande (command window)

      %% 2. Création de vecteurs
      % créer un vecteur ligne nommé vecC égal à [1 4 7 3]
      % transformer vecC en vecteur colonne et l'assigner à vecA
      % créer un vecteur vecB qui contient la suite [0, 2, 4, 6, 8, ..., 42]

      % Question a) : à quoi sert le signe « ; » à la fin de chaque commande ?
      % Question b) : peut-on nommer une variable « vec B » sous Octave ? Pourquoi ?

      %% 3. Simulation d'un signal sinusoïdal
      % définir la fréquence du signal, nommée F, égale à 400 Hz
      % définir l'amplitude du signal, nommée A, égale à 5
      % définir la phase du signal, nommée phi, égale à 120°
      % définir la fréquence d'échantillonnage Fe de votre choix

      % Question c) : comment avez-vous choisi Fe (selon quelle contrainte) ?

      % définir le nombre d'échantillons N égal à 150
      % créer un vecteur temps en secondes nommé t
      % créer un vecteur signal nommé s

      %% 4. Affichage du signal simulé en fonction du temps
      % ouvrir la fenêtre de figure numérotée 2
      % afficher le signal
      % ajouter un titre
      % ajouter une légende à l'axe des abscisses
      % ajouter une légende à l'axe des ordonnées

      %% 5. Étude du spectre du signal simulé
      % (choisissez vous-même des noms de variables pertinents)
      % calculer la transformée de Fourier (TF) du signal
      % calculer le module de la TF
      % créer l'abscisse de la représentation en fréquence
      % ouvrir la fenêtre de figure numérotée 10
      % afficher le module de la TF
      % ajouter un titre
      % ajouter une légende à chaque axe

      % Question d) : pourquoi affiche-t-on le module de la TF et pas la TF elle-même ?

      %% 6. Lecture du fichier 'song978.wav', enregistré dans le même dossier que ce script
      % obtenir le vecteur signal et la fréquence d'échantillonnage du fichier

.. only:: lang_en

   .. code-block:: matlab

      %% 1. Clean the working environment
      % clear the variables of the workspace
      % close all open figures
      % clear the command window

      %% 2. Creating vectors
      % create a row vector named vecC equal to [1 4 7 3]
      % turn vecC into a column vector and assign it to vecA
      % create a vector vecB that contains the sequence [0, 2, 4, 6, 8, ..., 42]

      % Question a): what is the ";" at the end of each command for?
      % Question b): can a variable be named "vec B" in Octave? Why?

      %% 3. Simulating a sine signal
      % define the signal frequency, named F, equal to 400 Hz
      % define the signal amplitude, named A, equal to 5
      % define the signal phase, named phi, equal to 120°
      % define a sampling frequency Fe of your choice

      % Question c): how did you choose Fe (according to which constraint)?

      % define the number of samples N equal to 150
      % create a time vector in seconds named t
      % create a signal vector named s

      %% 4. Plotting the simulated signal versus time
      % open the figure window numbered 2
      % plot the signal
      % add a title
      % add a label to the x axis
      % add a label to the y axis

      %% 5. Spectrum of the simulated signal
      % (choose relevant variable names yourself)
      % compute the Fourier transform (FT) of the signal
      % compute the modulus of the FT
      % create the frequency axis
      % open the figure window numbered 10
      % plot the modulus of the FT
      % add a title
      % add a label to each axis

      % Question d): why do we plot the modulus of the FT and not the FT itself?

      %% 6. Reading the file 'song978.wav', saved in the same folder as this script
      % get the signal vector and the sampling frequency of the file

Partie 2 · « Qui » se cache derrière ce spectre ?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Le code détaillé n'est pas demandé, mais justifiez vos réponses. La
figure ci-dessous montre le module de la transformée de Fourier d'un
unique signal temporel :math:`s_1(t)`.

.. figure:: ../figures/examen2_s1.png
   :width: 50%

   Module de la TFD de :math:`s_1(t)`.

1. Quelles fréquences (physiques) le signal contient-il ?
2. Quelle est la fréquence d'échantillonnage de :math:`s_1(t)` ?
3. Quel est le pas fréquentiel :math:`\Delta f` du signal échantillonné
   :math:`s_1(t)` ?

**Question bonus.** La figure de gauche ci-dessous montre le module de la
transformée de Fourier d'un unique signal temporel :math:`s_2(t)`. On
définit :math:`s_3(t) = s_1(t) * s_2(t)`, où :math:`*` est la convolution.
Complétez la figure de droite avec le module de la transformée de Fourier
de :math:`s_3(t)`.

.. figure:: ../figures/examen2_s2_s3.png
   :width: 90%

   À gauche, module de la TFD de :math:`s_2(t)` ; à droite, axes à
   compléter pour :math:`s_3(t)`.
