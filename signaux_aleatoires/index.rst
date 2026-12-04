Signaux aléatoires
==================

.. toctree::
   :hidden:
   :caption: Cours magistraux (CM)

   cm/01_introduction
   cm/02_caracterisation
   cm/03_estimation
   cm/04_filtrage_adapte

.. toctree::
   :hidden:
   :caption: Projets

   projet/projet_psm
   projet/projet_eti

Module *Signaux aléatoires : origines et traitements* du tronc commun ETI/PSM
de CPE Lyon, en 4\ :sup:`e` année (semestre S7). Ce module est enseigné avec
Marion Foare.

Présentation
------------

Un signal mesuré n'est jamais parfaitement connu : il est entaché de bruit,
et certains phénomènes sont eux-mêmes aléatoires. Le module donne les
outils pour **caractériser**, **estimer** et **filtrer** les signaux
aléatoires : rappels de probabilités, stationnarité et ergodicité,
densité spectrale de puissance, bruits blancs et colorés, estimateurs
statistiques et spectraux, détection par filtrage adapté.

Objectifs
---------

À l'issue du module, vous saurez :

- classer un signal et identifier l'origine physique d'un bruit ;
- décrire un signal aléatoire par ses moments, son autocorrélation et sa
  densité spectrale de puissance ;
- vérifier la stationnarité et l'ergodicité d'un processus ;
- prédire l'effet d'un filtre linéaire sur un signal aléatoire et mesurer un
  rapport signal à bruit ;
- choisir et paramétrer un estimateur de la DDP, de la moyenne, de
  l'autocorrélation ou de la DSP, en arbitrant entre biais et variance ;
- détecter un signal connu noyé dans le bruit à l'aide d'un filtre adapté.

Organisation
------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Séance
     - Contenu
   * - :doc:`cm/01_introduction`
     - Classifications des signaux, sources physiques de bruit, rappels de
       probabilités.
   * - :doc:`cm/02_caracterisation`
     - Moments statistiques, stationnarité, ergodicité, DSP, bruits blancs et
       colorés, SNR, filtrage linéaire d'un signal aléatoire.
   * - :doc:`cm/03_estimation`
     - Biais, variance et précision d'un estimateur ; estimation de la DDP,
       de la moyenne, de l'autocorrélation ; périodogramme, estimateurs
       moyenné et de Welch.
   * - :doc:`cm/04_filtrage_adapte`
     - Problème de détection, approches naïves, filtre adapté (bruit blanc,
       coloré, quelconque).
   * - :doc:`projet/projet_psm`
     - Projet PSM : caractérisation du bruit d'un circuit de conditionnement
       et détection d'oscillations de faible amplitude (4 séances de 4 h).
   * - :doc:`projet/projet_eti`
     - Projet ETI : chaîne de transmission numérique complète (6 séances).

.. admonition:: Prérequis

   Transformée de Fourier, convolution, filtrage linéaire
   (voir :doc:`../traitement_signal/index`), probabilités de base.
