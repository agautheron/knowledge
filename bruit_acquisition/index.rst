Bruit d'un système d'acquisition optique
========================================

.. toctree::
   :hidden:
   :maxdepth: 2

   notations
   01_modele
   02_cameras
   03_photodiodes
   04_detecteurs_gain
   05_spectrometres
   06_protocole

*Notes de cours, niveau M2.*

Toute mesure optique se termine par un nombre : un niveau de gris, une
tension, un nombre de coups. Ce nombre fluctue d'une acquisition à
l'autre, et d'un pixel à l'autre, même quand la scène ne change pas. Savoir
**d'où viennent ces fluctuations**, les **modéliser** et les **mesurer**
est indispensable pour choisir un détecteur, régler un temps de pose, fixer
le nombre d'images à moyenner ou annoncer une incertitude honnête.

Ces notes suivent un fil conducteur unique : un **modèle linéaire** qui
relie le nombre de photons reçus au signal numérique, avec quelques sources
de bruit indépendantes. Ce modèle est celui de la norme **EMVA 1288**,
publiée par l'*European Machine Vision Association* pour caractériser les
caméras. Il s'étend sans difficulté aux photodiodes, aux détecteurs à gain
interne et aux spectromètres. Le dernier chapitre en tire un **protocole
pratique**, applicable en salle de TP avec un matériel modeste.

Objectifs
---------

À l'issue du cours, vous saurez :

- distinguer bruit temporel et bruit spatial (bruit fixe), et additionner
  correctement des bruits indépendants ;
- écrire le modèle linéaire d'une caméra et en déduire le rapport signal
  sur bruit, la dynamique et le seuil de détection ;
- mesurer le gain de conversion d'une caméra par la courbe de transfert
  photonique, sans source étalonnée ;
- établir le bilan de bruit d'une photodiode suivie d'un amplificateur
  transimpédance, et interpréter une densité spectrale et une déviation
  d'Allan ;
- tenir compte du facteur d'excès de bruit des détecteurs à gain (PMT,
  APD, EMCCD) et des non-linéarités du comptage de photons (SPAD) ;
- propager les incertitudes d'une mesure de réflectance au spectromètre ;
- conduire un protocole complet de caractérisation et l'analyser avec les
  scripts fournis.

Plan du cours
-------------

Les symboles et unités sont rassemblés dans la page :doc:`notations`.

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Chapitre
     - Contenu
   * - :doc:`01_modele`
     - Variables aléatoires, addition quadratique, bruit temporel et
       spatial, densité spectrale et bande passante, bruit de photons,
       quantification, modèle linéaire EMVA 1288, rapport signal sur bruit.
   * - :doc:`02_cameras`
     - Bruit de lecture, courant d'obscurité, DSNU et PRNU, CCD, CMOS et
       sCMOS, bruit télégraphique, courbe de transfert photonique,
       spectre spatial.
   * - :doc:`03_photodiodes`
     - Amplificateur transimpédance, bruit de grenaille, bruit de Johnson,
       bruit de l'amplificateur, NEP, bruit en :math:`1/f`, déviation
       d'Allan.
   * - :doc:`04_detecteurs_gain`
     - Facteur d'excès de bruit, PMT, APD, EMCCD, comptage de photons,
       temps mort, coups d'obscurité, *afterpulsing*.
   * - :doc:`05_spectrometres`
     - Correction d'obscurité et de référence, rapport signal sur bruit
       spectral, moyennage, regroupement de pixels, lumière parasite.
   * - :doc:`06_protocole`
     - Protocole de caractérisation inspiré d'EMVA 1288 : montage, liste
       des acquisitions, analyse avec les scripts Python et MATLAB,
       variantes pour la photodiode et le spectromètre.

Chaque chapitre se termine par des **exercices corrigés** : essayez de les
résoudre avant de déplier la solution.

Prérequis
---------

- Probabilités : moyenne, variance, lois de Poisson et de Gauss.
- Notions de traitement du signal : transformée de Fourier, filtrage.
- Radiométrie : éclairement et équation de la caméra (voir le
  :doc:`chapitre 3 <../radiometrie/03_transferts>` et le
  :doc:`chapitre 7 <../radiometrie/07_detection>` des notes de
  radiométrie).

Scripts
-------

Les scripts d'analyse sont fournis en Python et en MATLAB. Exécutés sans
argument, ils s'appliquent à des données **simulées** dont on connaît les
paramètres, ce qui permet de vérifier l'analyse avant de l'appliquer à de
vraies mesures. Les versions MATLAB n'utilisent aucune boîte à outils.

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Script
     - Rôle
   * - ``emva_analyse``
     - Courbe de transfert photonique, gain :math:`K`, rendement quantique,
       bruit d'obscurité, dynamique, rapport signal sur bruit ;
       ``non_uniformites`` pour la DSNU et la PRNU.
   * - ``psd_allan``
     - Densité spectrale de bruit ramenée en courant, NEP, bruit intégré,
       déviation d'Allan.
   * - ``spectro_snr``
     - Réflectance et incertitude pixel par pixel, gain du spectromètre.
