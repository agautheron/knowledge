Comparer MCX et Redbird
=======================

.. toctree::
   :hidden:
   :maxdepth: 2

   01_conventions
   02_cw
   03_temporel
   04_detecteurs
   05_jacobiens
   06_atelier
   references

*Notes de cours : trucs et astuces.*

`MCX <https://mcx.space>`_ (*Monte Carlo eXtreme*) suit des photons un par
un dans une grille de voxels, sur GPU [Fang2009]_ [Yu2018]_. `Redbird
<https://github.com/fangq/redbird>`_ résout l'équation de diffusion par
éléments finis sur un maillage tétraédrique [Fang2008]_ [FangTMI2009]_. Les deux codes sont du même
auteur, partagent le format des propriétés optiques et s'appellent l'un
l'autre ; on les compare pourtant rarement du premier coup. Un écart de
30 %, un facteur 2 ou une phase décalée viennent presque toujours d'une
**convention**, pas d'un bug : repère des voxels, point où l'on lit le
détecteur, fluence ou réflectance, portes temporelles trop courtes, ordre
des paires source-détecteur.

Ces notes rassemblent ces pièges et la façon de les éviter. Elles
supposent connus le principe du Monte Carlo et l'approximation de la
diffusion (voir les cours *Radiative Transfer* et *Biomedical Optics*).
Les sources sont rassemblées dans la page :doc:`references`.

Règles d'or
-----------

.. list-table::
   :header-rows: 1
   :widths: 5 45 50

   * -
     - Règle
     - Pourquoi
   * - 1
     - Construire le maillage **sur la grille de voxels** et poser
       ``cfg.issrcfrom0 = 1`` dans MCX.
     - Les deux codes partagent alors exactement le même repère ; plus
       d'erreur d'un demi-voxel.
   * - 2
     - Passer :math:`\mu_s = \mu_s'/(1-g)` et :math:`g` à MCX,
       :math:`\mu_s'` à Redbird, avec le **même indice** :math:`n`.
     - La diffusion ne voit que :math:`\mu_s'` ; :math:`n` fixe à la fois
       la vitesse et la réflexion au bord.
   * - 3
     - ``isreflect = 1`` dans MCX si le milieu a :math:`n \neq 1`.
     - Redbird applique toujours la condition de bord de Robin avec
       :math:`R_{\text{eff}}(n)`.
   * - 4
     - Comparer **la même grandeur au même point** : fluence ou
       réflectance, à :math:`z = 0` ou à :math:`z = \ell_{tr}`.
     - Redbird lit ses détecteurs à :math:`\ell_{tr}` sous la surface :
       jusqu'à 50 % d'écart sinon.
   * - 5
     - Ne comparer qu'à plus de 5 :math:`\ell_{tr}` de la source et loin
       des bords latéraux du domaine.
     - La diffusion est fausse près de la source ; un domaine trop petit
       perd des photons que le Monte Carlo aurait comptés.
   * - 6
     - Choisir ``tend`` assez long (> 10 ns pour les faibles absorptions).
     - Les photons plus lents que ``tend`` sont perdus pour la fluence de
       MCX.
   * - 7
     - Lire l'ordre des paires source-détecteur dans ``sd``, ne jamais le
       supposer.
     - MCX, redbirdpy et Redbird MATLAB n'utilisent pas le même ordre.
   * - 8
     - Vérifier la **règle de somme** :math:`\sum_k J_k / M = -\langle L
       \rangle`.
     - Elle teste d'un coup le signe, la normalisation et le volume des
       jacobiens.

Plan
----

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Chapitre
     - Contenu
   * - :doc:`01_conventions`
     - Deux modèles, un repère : unités, propriétés optiques, voxels et
       nœuds, maillage sur la grille, conditions aux limites, sources.
   * - :doc:`02_cw`
     - Régime continu : point de comparaison, zone de validité de la
       diffusion, taille du domaine, bruit Monte Carlo.
   * - :doc:`03_temporel`
     - Portes temporelles, troncature par ``tend``, vitesse de la lumière,
       TPSF, domaine fréquentiel et conventions de phase.
   * - :doc:`04_detecteurs`
     - Fluence ou réflectance, :math:`\phi/(2A)` et formule de Kienle,
       rayon des détecteurs, moyennage sur des voxels.
   * - :doc:`05_jacobiens`
     - Born et Rytov, rejeu et méthode adjointe, signe, ordre des paires,
       normalisation nodale ou voxel, règle de somme.
   * - :doc:`06_atelier`
     - Procédure complète, scripts Python et MATLAB, tableau de
       dépannage, liste de contrôle.

Scripts
-------

Les scripts sont fournis en Python (``redbirdpy``, ``pmcx``) et en MATLAB
(Redbird, ``mcxlab``) :

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Script
     - Rôle
   * - ``grille_tetra``
     - Maillage tétraédrique construit sur la grille de voxels de MCX
       (6 tétraèdres par voxel) ; moyenne des nœuds par voxel.
   * - ``compare_cw``
     - Fluence et réflectance en régime continu.
   * - ``compare_temporel``
     - TPSF, domaine fréquentiel, transformée de Fourier.
   * - ``compare_jacobien``
     - Jacobien en absorption, différence finie, règle de somme, rejeu
       MCX.

.. important::

   Aucun GPU n'était disponible pour préparer ces notes. Les parties
   Redbird et analytiques des scripts ont été exécutées (Python et Octave) ;
   les parties MCX sont écrites d'après la documentation de ``mcxlab`` et
   ``pmcx`` mais **n'ont pas été exécutées**. Les courbes « MC » des
   figures viennent d'un petit Monte Carlo CPU écrit pour l'occasion
   (``figures/mc_cpu.py`` : milieu semi-infini, diffusion isotrope,
   réflexion de Fresnel, sur le principe de MCML [Wang1995]_), **pas de
   MCX**.
