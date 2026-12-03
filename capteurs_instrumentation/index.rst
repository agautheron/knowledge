Capteurs et instrumentation
===========================

.. toctree::
   :hidden:
   :caption: Travaux dirigés (TD)

   td/td1_capteur_integre
   td/td2_thermistance
   td/td3_jauges_pression
   td/td4_accelerometre
   td/td5_dosage_chimique

.. toctree::
   :hidden:
   :caption: Travaux pratiques (TP)

   tp/tp1_reglages
   tp/tp2_pression
   tp/tp3_temperature
   tp/tp4_pesage
   tp/tp5_quatre_fils

Unité d'enseignement *Capteurs et instrumentation* (EI8 GB002) du
département Génie biomédical de Polytech Lyon (Université Claude Bernard
Lyon 1), en 4\ :sup:`e` année.

Présentation
------------

Le module étudie le principe de la mesure par un capteur : principes
généraux des mesures et des capteurs, élément de transduction,
conditionnement pour la lecture. Les TD traitent différents conditionneurs
(mesure directe, mesure différentielle en pont) ainsi que la compensation
du décalage ou de la dérive, pour réduire l'erreur de mesure. Les TP
proposent l'étude pratique de capteurs de pression, de température et de
pesage, et des erreurs d'auto-échauffement ; ils demandent de réaliser une
compensation de décalage ou de calculer les éléments d'un conditionneur
pour obtenir une lecture directe.

Objectifs
---------

À l'issue du module, vous saurez :

- décomposer un capteur composite en corps d'épreuve et en transductions
  élémentaires ;
- établir la tension de sortie d'un montage potentiométrique ou d'un pont
  (Wheatstone, Sauty) et en déduire sa sensibilité ;
- dimensionner un conditionneur pour une étendue de mesure, une sensibilité
  et un équilibre au repos imposés ;
- compenser un décalage par une résistance série ou parallèle, et analyser
  sa dérive en température ;
- linéariser un capteur non linéaire (thermistance) ;
- estimer les incertitudes de mesure, l'erreur de linéarité et l'erreur
  d'auto-échauffement.

Organisation
------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Séance
     - Contenu
   * - :doc:`td/td1_capteur_integre`
     - Capteur de température intégré en source de courant ; montage
       différentiel, incertitudes, décalage, auto-échauffement.
   * - :doc:`td/td2_thermistance`
     - Thermistance en pont de Wheatstone ; linéarisation, erreur de
       linéarité, auto-échauffement.
   * - :doc:`td/td3_jauges_pression`
     - Capteur de pression à jauges d'extensométrie ; pont alimenté en
       courant, compensation thermique du décalage.
   * - :doc:`td/td4_accelerometre`
     - Accéléromètre capacitif ; pont de Sauty, compensation du décalage.
   * - :doc:`td/td5_dosage_chimique`
     - Capteur composite : dosage d'une espèce chimique par conduction
       thermique.
   * - :doc:`tp/tp1_reglages`
     - Prise en main du multimètre et de l'alimentation ; mesures 2 et 4
       fils, pont diviseur réglable.
   * - :doc:`tp/tp2_pression`
     - Étalonnage d'un capteur de pression différentielle intégré ;
       compensation de l'offset, lecture directe.
   * - :doc:`tp/tp3_temperature`
     - Capteur de température AD590 et linéarisation d'une thermistance.
   * - :doc:`tp/tp4_pesage`
     - Capteur de pesage à jauges ; étalonnage, compensation, lecture
       directe.
   * - :doc:`tp/tp5_quatre_fils`
     - Mesure de résistance en 4 fils ; erreur d'auto-échauffement d'une
       sonde Pt100.

Les corrigés ne sont pas publiés.

Conseils
--------

- Donnez toujours l'expression littérale avant l'application numérique.
- Les questions d'un même exercice sont souvent indépendantes : ne restez
  pas bloqué sur l'une d'elles.
- En TP, les mesures sont des mesures de précision : refaites le zéro du
  multimètre à chaque changement de fonction, et notez l'incertitude de
  chaque lecture (voir la notice de l'appareil).
