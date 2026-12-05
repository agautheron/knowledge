Caractérisation d'un détecteur à gain
=====================================

Objet
-----

Mesurer le facteur d'excès de bruit d'un détecteur à multiplication
(EMCCD, PMT en mode analogique), ou le taux d'obscurité, le temps mort et
l'*afterpulsing* d'un détecteur en comptage de photons. Les modèles sont
exposés au :doc:`chapitre 4 </bruit_acquisition/04_detecteurs_gain>` du
cours sur le bruit.

Sécurité
--------

- Un PMT sous haute tension ne doit **jamais** être exposé à la lumière
  ambiante : couper la haute tension avant d'ouvrir l'enceinte.
- Respecter le flux maximal des SPAD et des EMCCD à fort gain : une
  surexposition les dégrade de façon permanente.

Mode opératoire
---------------

**EMCCD et PMT en mode analogique.** La courbe de transfert photonique
reste valable, avec une pente modifiée :
:math:`\sigma_y^2 - \sigma_{y,d}^2 = K\,G\,F^2\,(\mu_y - \mu_{y,d})`. On
mesure d'abord :math:`K` sans multiplication, puis la pente à chaque gain :
le rapport des deux donne :math:`G F^2`. Le gain seul se mesure par le
rapport des signaux moyens avec et sans multiplication, à éclairement
constant ; on en déduit :math:`F^2`.

**Comptage de photons.** On enregistre les instants d'arrivée (ou des
comptages sur des fenêtres courtes) :

- dans l'obscurité, pour obtenir le taux de coups d'obscurité ;
- à plusieurs flux connus (densités neutres étalonnées), pour tracer le
  taux mesuré en fonction du taux attendu et ajuster le temps mort ;
- l'histogramme des intervalles entre coups révèle le temps mort (zone
  vide aux courts intervalles) et l’*afterpulsing* (excès aux intervalles
  de quelques centaines de nanosecondes, au-dessus de l'exponentielle
  attendue) ;
- le rapport variance sur moyenne des comptages (facteur de Fano) vaut 1
  pour une statistique de Poisson ; il est inférieur à 1 quand le temps
  mort intervient, supérieur quand l’*afterpulsing* ou la diaphonie
  dominent.

Critères d'acceptation
----------------------

- Pente de la courbe de transfert sans multiplication conforme à la fiche
  caméra (:doc:`bruit_camera`).
- :math:`F^2` proche de 2 pour une EMCCD à fort gain, de 1.1 à 1.5 pour un
  PMT.
- Facteur de Fano égal à 1 à 5 % près aux faibles flux en comptage de
  photons.

Fiche de résultats
------------------

.. list-table::
   :header-rows: 1
   :widths: 50 25 25

   * - Grandeur
     - Valeur
     - Unité
   * - Gain de multiplication :math:`G` (à chaque réglage)
     -
     -
   * - Facteur d'excès de bruit :math:`F^2`
     -
     -
   * - Taux de coups d'obscurité
     -
     - s\ :sup:`-1`
   * - Temps mort
     -
     - ns
   * - Probabilité d'*afterpulsing*
     -
     - %
