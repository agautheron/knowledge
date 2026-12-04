Séance 2 · Génération de signaux, convolution et corrélation
============================================================

.. admonition:: Objectifs
   :class: objectives

   - Générer sous Octave un signal de caractéristiques données (plutôt que
     de lire un fichier ``.wav`` comme en séance 1).
   - Étudier la convolution et la corrélation à l'aide de deux programmes
     fournis.

1 · Génération d'un signal et représentation temporelle
-------------------------------------------------------

Créez un script ``TP1.m`` et repérez le répertoire où il est créé. En
suivant les recommandations de la séance 1, écrivez un programme qui :

- nettoie l'environnement de travail ;
- crée un vecteur de 1024 points contenant un signal sinusoïdal de
  fréquence 100 Hz échantillonné à 1000 Hz ;
- affiche ce signal en fonction du numéro des points ;
- affiche ce signal en fonction du temps en secondes, avec un titre et
  une légende sur chaque axe.

Exécutez le programme et vérifiez qu'aucune erreur de syntaxe n'est
signalée dans la fenêtre de commande. S'il y en a une, corrigez-la et
relancez ; sinon, créez-en une volontairement et observez le message
affiché.

Modifiez la fréquence du signal sinusoïdal et observez le résultat.

2 · Convolution
---------------

Récupérez les scripts ``audio_conv.m`` et ``audio_corr.m`` distribués pour
le cours (cette partie se fait sous MATLAB).

- Lancez ``audio_conv.m``.
- Essayez différentes combinaisons de signaux et retrouvez (comprenez) le
  principe du calcul de la convolution, ici décomposé et illustré.
- Supposez que :math:`y` est la réponse impulsionnelle d'un filtre :

  - observez le résultat de la convolution pour les deux sinus ; quel type
    de filtre est appliqué ?
  - quelle est la transformée de Fourier d'un sinus cardinal ? Déduisez-en
    la réponse en fréquence du filtre. Est-ce cohérent avec le résultat
    précédent ?
  - appliquez en entrée un Dirac. Quel signal obtenez-vous en sortie ?

3 · Corrélation
---------------

- Lancez ``audio_corr.m``.
- Essayez différentes combinaisons de signaux et retrouvez (comprenez) des
  résultats connus.
