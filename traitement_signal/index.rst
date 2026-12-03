Traitement du signal
====================

.. toctree::
   :hidden:
   :caption: Travaux pratiques (TP)

   tp/seance1_octave
   tp/seance2_convolution
   tp/seance3_echantillonnage_fft
   tp/examen

Module de bases du traitement du signal du diplôme d'État
d'audioprothésiste (1\ :sup:`re` année), à l'ISTR (Université Claude
Bernard Lyon 1).

Présentation
------------

Le module apporte les bases théoriques du traitement du signal : signaux
continus et discrets, transformée de Fourier, échantillonnage,
convolution, corrélation. Il comprend des cours, des travaux dirigés et des
travaux pratiques.

Les TP couvrent les bases du traitement numérique du signal (modélisation,
échantillonnage, quantification, calcul de transformée de Fourier,
convolution, corrélation). Ils se font avec le logiciel libre `GNU Octave
<https://octave.org>`__, compatible avec MATLAB.

Organisation
------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Séance
     - Contenu
   * - :doc:`tp/seance1_octave`
     - Prise en main d'Octave : commandes, vecteurs, scripts, figures ;
       lecture d'un fichier son ``.wav``.
   * - :doc:`tp/seance2_convolution`
     - Génération d'un signal sinusoïdal ; convolution et corrélation.
   * - :doc:`tp/seance3_echantillonnage_fft`
     - Échantillonnage, signaux composites et aléatoires ; spectre par
       FFT, prolongement par des zéros, signal porte, spectrogramme.
   * - :doc:`tp/examen`
     - Deux sujets d'examen de TP.

Les corrigés ne sont pas publiés.

Compte rendu
------------

Rédigez un compte rendu de TP qui indique les points jugés essentiels, les
difficultés rencontrées et les solutions trouvées. Séparez bien ce qui
relève du logiciel Octave de ce qui relève du traitement du signal.

Le compte rendu doit vous permettre de refaire très facilement le TP et de
maîtriser toutes les notions abordées. Pour chaque question, indiquez donc :
les commandes saisies, les copies d'écran des figures, et vos commentaires
et conclusions.

Certaines parties sont à préparer avant la séance : elles sont signalées
dans les énoncés.

Fichiers
--------

Les fichiers son (``song335.wav``) et les scripts ``audio_conv.m`` et
``audio_corr.m`` utilisés en séance sont distribués sur la plateforme
pédagogique du cours.
