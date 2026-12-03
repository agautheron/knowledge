Électronique numérique
======================

.. toctree::
   :hidden:
   :caption: Travaux pratiques (TP)

   tp/tp1_initiation
   tp/tp2_bascules
   tp/tp3_compteur_afficheur
   tp/tp4_cna

Module d'électronique numérique du diplôme d'État d'audioprothésiste, à
l'ISTR (Institut des sciences et techniques de la réadaptation, Université
Claude Bernard Lyon 1).

Présentation
------------

Le module donne aux futurs audioprothésistes une base de connaissances en
électronique numérique. Il fait suite à un module d'électronique analogique,
où sont enseignées les bases théoriques (tension, courant…) et pratiques
(manipulation des instruments).

Les travaux pratiques ont deux objectifs :

- (re)prendre en main les instruments et le matériel de base : platine de
  câblage, composants passifs, composants actifs, alimentation stabilisée,
  multimètre, générateur basse fréquence (GBF) et oscilloscope ;
- câbler différents circuits d'électronique numérique : portes logiques,
  bascules RS et D maître-esclave, compteur et afficheur, convertisseur
  numérique-analogique.

Organisation
------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Séance
     - Contenu
   * - :doc:`tp/tp1_initiation`
     - Alimentation stabilisée, GBF, oscilloscope, LED ; portes logiques du
       circuit SN7400.
   * - :doc:`tp/tp2_bascules`
     - Bascule RS asynchrone, bascule RSH et bascule D, bascule D
       maître-esclave.
   * - :doc:`tp/tp3_compteur_afficheur`
     - Compteur modulo 10, décodeur BCD et afficheur 7 segments.
   * - :doc:`tp/tp4_cna`
     - Convertisseur numérique-analogique à échelle R-2R.

Les corrigés ne sont pas publiés.

Conseils
--------

- Gardez à portée de main la documentation technique (*datasheet*) de
  chaque circuit intégré : brochage, tension d'alimentation, niveaux
  logiques.
- Repérez l'encoche du boîtier : elle donne le sens de numérotation des
  broches.
- Protégez toujours une LED par une résistance en série.
- Une entrée de porte laissée en l'air n'est ni à l'état haut ni à l'état
  bas : reliez chaque entrée utilisée à un niveau défini.
