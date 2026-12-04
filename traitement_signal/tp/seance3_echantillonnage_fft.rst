Séance 3 · Échantillonnage et représentation spectrale
======================================================

.. admonition:: Objectifs
   :class: objectives

   - Étudier l'influence des paramètres de génération d'un signal
     échantillonné.
   - Représenter un signal dans le domaine fréquentiel : transformée de
     Fourier discrète (TFD) et FFT.
   - Comprendre l'effet du prolongement par des zéros, d'un retard, et lire
     un spectrogramme.

Plusieurs types de signaux sont générés et observés en temps et en
fréquence. Écrivez de préférence un programme Octave par partie
indépendante.

1 · Synthèse de signaux et échantillonnage
------------------------------------------

Signaux échantillonnés et paramètres associés
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Écrivez un programme qui génère les signaux sinusoïdaux suivants et
affiche, sur une même figure, les 100 premiers échantillons de chacun en
fonction du temps.

.. list-table::
   :header-rows: 1

   * - Signal
     - :math:`F_e` (Hz)
     - Fréquence (Hz)
     - Nombre de points
   * - 1
     - 1000
     - 100
     - 512
   * - 2
     - 1000
     - 200
     - 1024
   * - 3
     - 2000
     - 200
     - 512
   * - 4
     - 2000
     - 200
     - 1024
   * - 5
     - 44 100
     - 50
     - 44 100
   * - 6
     - 44 100
     - 20 000
     - 44 100
   * - 7
     - 5000
     - 4000
     - 2048

- Exécutez le programme et corrigez les éventuelles erreurs.
- Comparez les différents cas et concluez.
- Écoutez les signaux 1 et 2 (commande ``sound``, ou ``wavplay`` selon la
  version). Faites varier la fréquence d'échantillonnage de lecture.
  Comparez le signal 1 écouté avec :math:`F_e = 1000` Hz et le signal 2
  avec :math:`F_e = 2000` Hz. Concluez.

Signaux particuliers
~~~~~~~~~~~~~~~~~~~~

*Signal composite.* Écrivez un programme qui crée et affiche un signal
formé de deux sinus de même amplitude, de fréquences
:math:`F_1 = 100` Hz et :math:`F_2 = 200` Hz (avec :math:`F_e = 1000` Hz).
Exécutez-le et corrigez les éventuelles erreurs.

*Signal aléatoire.* Écrivez un programme qui crée et affiche un signal
aléatoire d'amplitude comprise entre −1 et +1 (cherchez dans l'aide
comment tirer un nombre aléatoire). Quelle est la fréquence
d'échantillonnage correspondante ? Exécutez-le et corrigez les éventuelles
erreurs.

2 · Représentation spectrale : TFD et FFT
-----------------------------------------

Spectre d'un signal composite
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- À l'aide des fonctions ``fft`` et ``abs``, affichez le module de la
  transformée de Fourier (le spectre) du signal composite précédent.
- Où se situe la fréquence :math:`f = 0` ?
- Quel doit être l'axe des fréquences du spectre ? Créez-le et affichez le
  spectre en fonction de la fréquence. Comparez à la théorie.
- On peut retrouver « artificiellement » l'allure du cas continu : placez
  :math:`f = 0` au centre de l'affichage avec la fonction ``fftshift``.

Prolongement par des zéros (*zero-padding*)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Reprenez les questions précédentes avec le même signal auquel on ajoute
:math:`M` valeurs nulles, par exemple de deux façons :

.. math::

   \text{(i)}\quad
   \Big[\,\underbrace{x_1 \;\cdots\; x_N}_{\text{vecteur initial}}\;
   \underbrace{0 \;\cdots\; 0}_{M \text{ zéros}}\,\Big]
   \qquad\qquad
   \text{(ii)}\quad
   \Big[\,\underbrace{0 \;\cdots\; 0}_{M/2 \text{ zéros}}\;
   \underbrace{x_1 \;\cdots\; x_N}_{\text{vecteur initial}}\;
   \underbrace{0 \;\cdots\; 0}_{M/2 \text{ zéros}}\,\Big]

- Commentez et analysez les résultats.
- Relancez les programmes (sans et avec zéros) avec :math:`F_1 = 180` Hz
  et :math:`F_2` inchangée. Observez l'effet de la valeur de :math:`M`.
- Quels sont les avantages et les inconvénients du prolongement par des
  zéros ?

Signal porte
~~~~~~~~~~~~

- Créez un signal porte. Affichez ce signal, son spectre et sa phase
  (fonction ``angle``). Concluez.
- Créez un nouveau signal porte, retardé par rapport au précédent.
  Affichez ce signal, son spectre et sa phase. Concluez.

Pour aller plus loin
~~~~~~~~~~~~~~~~~~~~

- Représentez la transformée de Fourier discrète du signal
  ``song335.wav`` de la séance 1.
- Quelles sont les trois fréquences physiques les plus élevées contenues
  dans le signal ?
- Représentez le spectrogramme du signal :math:`s`, avec une FFT calculée
  par tranches de 256 échantillons et un recouvrement de 64 échantillons
  (fonction ``specgram`` d'Octave, ``spectrogram`` sous MATLAB). Commentez
  la figure.
