Synthèse de filtres numériques
==============================

.. toctree::
   :hidden:
   :caption: Cours magistraux (CM)

   cm/01_rif
   cm/02_rii

Partie « Filtrage numérique » du module *Filtrage numérique avancé* de CPE
Lyon, en 4\ :sup:`e` année PSM (semestre S8). Ce module est préparé avec
Mathieu Bajodek et Abdelbassat Massouri.

Diapositives de présentation du module : `cadre du module <slides/partie0/index.html>`__.

Présentation
------------

Le module part du profil fréquentiel désiré pour aboutir à un filtre
numérique implémenté sur une cible matérielle. Cette partie traite de la
**synthèse** : obtenir les coefficients d'un filtre RIF ou RII qui respecte
un gabarit.

Objectifs
---------

À l'issue du module, vous saurez :

- synthétiser des filtres numériques complexes et leur associer des
  structures de réalisation ;
- quantifier et gérer les problèmes d'implémentation des filtres numériques
  (quantification, arrondi, cycles limites) ;
- implémenter un filtre numérique sur une architecture matérielle (DSP,
  FPGA).

Organisation
------------

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Partie
     - Contenu
   * - 1 · Filtrage numérique
     - CM de synthèse de filtres (2 h) : :doc:`cm/01_rif` et
       :doc:`cm/02_rii` ; TP de synthèse de filtres RII/RIF (4 h) ; TP de
       filtrage prédictif autorégressif (4 h).
   * - 2 · Structures de réalisation et application au contrôle
     - CTP sur les structures de réalisation (4 h) ; TP sur les
       correcteurs RST (4 h).
   * - 3 · Implémentation sur cible matérielle
     - Projet d'implémentation sur FPGA pour des signaux audio (12 h).

Chaque partie fait l'objet d'une note (évaluation de séance, compte rendu de
projet…).

.. admonition:: Prérequis

   Transformée en :math:`z`, transformée de Fourier à temps discret,
   convolution (voir :doc:`../traitement_signal/index`).
