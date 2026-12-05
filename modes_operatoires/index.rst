Modes opératoires
=================

.. toctree::
   :hidden:
   :maxdepth: 2

   bruit_camera
   bruit_photodiode
   bruit_spectrometre
   bruit_detecteurs_gain
   calibration_spectrale
   puissance_laser

*Fiches de manipulation : instrumentation optique.*

Un mode opératoire (MOP) dit **quoi faire, dans quel ordre, et comment
savoir que c'est réussi**. Chaque fiche suit le même plan :

.. list-table::
   :header-rows: 1
   :widths: 28 72

   * - Rubrique
     - Contenu
   * - Objet
     - Ce que la fiche permet d'obtenir, et ce qu'elle ne traite pas.
   * - Principe
     - Le modèle que l'on ajuste et les grandeurs mesurées.
   * - Matériel
     - Liste à vérifier avant de commencer.
   * - Sécurité
     - Risques propres à la manipulation (UV, laser, chaleur).
   * - Mode opératoire
     - Étapes numérotées, à suivre dans l'ordre.
   * - Analyse
     - Scripts Python et MATLAB : ils tournent sur des données simulées
       sans argument, sur les vôtres avec des fichiers CSV.
   * - Critères d'acceptation
     - Les seuils au-delà desquels on recommence ou on corrige.
   * - Fiche de résultats
     - Le tableau à remplir et à archiver avec les données brutes.

Fiches
------

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Fiche
     - Résultat
   * - :doc:`bruit_camera`
     - Gain de conversion, rendement quantique, bruit d'obscurité,
       saturation, dynamique, DSNU et PRNU d'une caméra, sur un banc
       inspiré d'EMVA 1288.
   * - :doc:`bruit_photodiode`
     - Densité spectrale de bruit d'un récepteur à photodiode et
       amplificateur transimpédance, bruit de grenaille, stabilité.
   * - :doc:`bruit_spectrometre`
     - Gain, bruit d'obscurité, linéarité, lumière parasite et stabilité
       d'un spectromètre ; incertitude d'une réflectance.
   * - :doc:`bruit_detecteurs_gain`
     - Facteur d'excès de bruit (EMCCD, PMT), taux d'obscurité, temps mort
       et *afterpulsing* en comptage de photons.
   * - :doc:`calibration_spectrale`
     - Relation pixel :math:`\to \lambda` d'un spectromètre fibré
       compact ou d'un spectrographe imageur, résolution, contrôle par un
       laser de référence.
   * - :doc:`puissance_laser`
     - Courbe consigne :math:`\to` puissance d'un laser, seuil, linéarité,
       hystérésis, stabilité et bilan d'incertitude.

Les quatre premières fiches mettent en pratique le cours
:doc:`/bruit_acquisition/index` ; elles n'ont besoin ni de la calibration
spectrale ni d'une source étalonnée en puissance. Les deux dernières
établissent ces étalonnages, utiles pour exprimer un résultat en longueur
d'onde ou en unités physiques.

.. note::

   Les valeurs numériques des exemples (coefficients, incertitudes du
   puissance-mètre) sont **simulées** ou typiques. Remplacez-les par
   celles de vos instruments : notice, certificat d'étalonnage, mémoire
   du spectromètre.

Les longueurs d'onde des raies viennent de la base de données
atomiques du NIST [NIST-ASD]_ ; le vocabulaire et le traitement des
incertitudes suivent le VIM [VIM]_ et le GUM [GUM]_.

.. [NIST-ASD] A. Kramida, Yu. Ralchenko, J. Reader et NIST ASD Team,
   *NIST Atomic Spectra Database* (version 5), National Institute of
   Standards and Technology, Gaithersburg.
.. [VIM] JCGM 200:2012, *International vocabulary of metrology – Basic
   and general concepts and associated terms (VIM)*, 3\ :sup:`e` édition.
.. [GUM] JCGM 100:2008, *Evaluation of measurement data – Guide to the
   expression of uncertainty in measurement (GUM)*.
