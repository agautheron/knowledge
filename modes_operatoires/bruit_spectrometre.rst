Caractérisation du bruit d'un spectromètre
==========================================

Objet
-----

Mesurer le gain, le bruit d'obscurité, la linéarité, la lumière
parasite et la stabilité d'un spectromètre compact, et l'incertitude d'une
réflectance. Les modèles de bruit sont exposés au
:doc:`chapitre 5 </bruit_acquisition/05_spectrometres>` du cours sur le
bruit ; la calibration en longueur d'onde fait l'objet de la fiche
:doc:`calibration_spectrale`.

Un spectromètre compact est une caméra linéaire placée derrière un réseau
(:doc:`/bruit_acquisition/05_spectrometres`) : le protocole reprend les séries des caméras,
pixel par pixel, en tirant parti du fait qu'un seul spectre contient déjà
toute une gamme de signaux.

Quelle source faut-il ?
-----------------------

Pour **caractériser le bruit**, il ne faut **ni source étalonnée en
puissance, ni lampe à raies** : il faut une source **stable** et à large
spectre. La méthode repose sur la statistique du signal (variance contre
moyenne), pas sur sa valeur absolue. Les deux autres sources servent à
deux étalonnages distincts, à faire **avant** si l'on veut exprimer les
résultats en longueur d'onde ou en unités physiques :

.. list-table::
   :header-rows: 1
   :widths: 26 30 44

   * - Source
     - Sert à
     - Remarques
   * - Halogène stabilisée, LED régulée
     - bruit, gain :math:`K`, linéarité, SNR, dérive
     - stabilité meilleure que 0.1 % sur la durée d'une série ; pas
       besoin d'étalonnage
   * - Lampe à raies (Hg-Ar, Ne, Kr), laser à raie connue
     - **étalonnage spectral** : relation pixel :math:`\to \lambda`,
       résolution
     - voir :doc:`calibration_spectrale`
   * - Source étalonnée en éclairement ou en luminance (lampe FEL,
       sphère intégrante raccordée)
     - **étalonnage radiométrique** : réponse spectrale absolue
       (W nm\ :sup:`-1` par coup)
     - indispensable seulement pour une mesure absolue ; une réflectance
       ou une transmittance n'en a pas besoin (rapport à une référence)

Matériel
--------

- Le spectromètre, sa fibre d'entrée (fixée au banc : une fibre qui bouge
  change le couplage de quelques pourcents) et son logiciel, ou mieux un
  accès direct aux spectres bruts (``seabreeze``, SDK du fabricant).
- Une lampe halogène stabilisée, allumée 30 minutes avant les mesures.
- Un bouchon opaque pour l'entrée de la fibre (ou l'obturateur interne).
- Des densités neutres ou un atténuateur fibré, pour faire varier le
  niveau sans changer le temps d'intégration.
- Un filtre passe-haut coupant (par exemple coupure vers 500 nm) pour la
  lumière parasite.
- La référence de réflectance (Spectralon) et l'échantillon, si l'on
  mesure une réflectance.

Sécurité
--------

- La lampe halogène chauffe fortement : ne pas la toucher, la laisser
  refroidir avant de la déplacer.
- Ne pas regarder la sortie de la fibre éclairée par la lampe.

Mode opératoire
---------------

Réglages
~~~~~~~~

1. **Désactiver tous les traitements automatiques** : correction
   d'obscurité électrique, correction de non-linéarité, lissage
   (*boxcar*), moyennage interne. On veut les comptes bruts ; on
   appliquera les corrections soi-même, en connaissance de cause.
2. Noter le modèle, le numéro de série, la fente, le réseau, la
   température du détecteur (si elle est régulée), la version du logiciel
   et les coefficients d'étalonnage spectral en mémoire.
3. Laisser le spectromètre sous tension au moins 30 minutes : l'offset
   et le courant d'obscurité dérivent avec la température.
4. Régler le temps d'intégration :math:`t_{\text{int}}` pour que le
   maximum du spectre de référence atteigne 70 à 85 % de la saturation,
   et vérifier qu'**aucun** pixel ne sature.

Séries d'acquisition
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 10 40 50

   * - Série
     - Acquisition
     - Ce qu'on en tire
   * - A
     - Obscurité (entrée bouchée), :math:`N = 100` spectres, à 5 temps
       d'intégration de :math:`t_{\min}` à :math:`t_{\max}`
     - offset par pixel (ordonnée à l'origine), courant d'obscurité par
       pixel (pente), bruit de lecture :math:`\sigma_{y,d}` (écart-type à
       :math:`t_{\min}`), pixels chauds
   * - B
     - Halogène, :math:`N = 100` spectres à :math:`t_{\text{int}}`, puis
       la même chose à 3 ou 4 niveaux (densités neutres)
     - courbe de transfert photonique pixel par pixel : gain :math:`K`,
       vérification de la pente unique
   * - C
     - Halogène à niveau fixe, 10 spectres à 8 temps d'intégration de
       10 à 95 % de la saturation
     - linéarité : signal corrigé divisé par :math:`t_{\text{int}}`,
       constant à 1 % près jusqu'à la limite de linéarité
   * - D
     - Séquence entrelacée : obscurité, référence, échantillon,
       référence, obscurité, :math:`N \geq 16` spectres chacun
     - réflectance et incertitude pixel par pixel (``spectro_snr``) ;
       dérive entre les deux références
   * - E
     - Halogène avec, puis sans, le filtre passe-haut
     - lumière parasite : signal résiduel du côté coupé, rapporté au
       signal sans filtre
   * - F
     - Halogène, un spectre toutes les 10 s pendant 1 h
     - dérive de la chaîne source + spectromètre, déviation d'Allan
       (``psd_allan`` appliqué à un pixel ou à une bande)

Analyse
-------

- **Série A.** Pour chaque pixel, régression du signal moyen sur
  :math:`t_{\text{int}}` : l'ordonnée est l'offset, la pente le courant
  d'obscurité (DN/s). Les pixels dont le courant d'obscurité dépasse cinq
  fois la médiane sont marqués « chauds ».
- **Série B.** Pour chaque niveau, variance temporelle (sur les
  :math:`N` spectres, après soustraction de l'obscurité moyenne) contre
  signal moyen, tous pixels confondus : une droite de pente :math:`K`
  (DN/e⁻). Une courbure vers le haut signale un bruit de source
  (fluctuations corrélées entre pixels) : on le vérifie en calculant la
  variance de la **différence** de deux spectres successifs, divisée par
  deux, qui élimine les fluctuations lentes.
- **Série C.** Le signal par unité de temps, normalisé à sa valeur aux
  faibles signaux, donne la courbe de non-linéarité ; on la compare au
  polynôme du fabricant.
- **Série D.** ``spectro_snr`` donne la réflectance, son incertitude et
  le SNR ; l'écart entre les deux références encadrant l'échantillon
  donne la dérive, à ajouter au bilan d'incertitude si elle dépasse
  l'incertitude statistique.
- **Série E.** Rapport du signal résiduel (bande coupée) au signal non
  filtré : typiquement :math:`10^{-3}` à :math:`10^{-4}` pour un
  spectromètre compact.

.. tab:: Python

   :download:`spectro_snr.py <scripts/spectro_snr.py>`

   .. literalinclude:: scripts/spectro_snr.py
      :language: python

.. tab:: MATLAB

   :download:`spectro_snr.m <scripts/spectro_snr.m>`

   .. literalinclude:: scripts/spectro_snr.m
      :language: matlab

Critères d'acceptation
----------------------

- Courbe de transfert photonique linéaire (:math:`R^2 > 0.99`), même
  pente à tous les niveaux à 3 % près.
- Non-linéarité inférieure à 1 % sur la plage utilisée, ou corrigée.
- Dérive entre deux références inférieure à l'incertitude statistique
  visée ; sinon, raccourcir la séquence ou remesurer la référence plus
  souvent.
- Lumière parasite compatible avec la mesure : inférieure au centième du
  plus faible signal utile.

Fiche de résultats
------------------

.. list-table::
   :header-rows: 1
   :widths: 50 25 25

   * - Grandeur
     - Valeur
     - Unité
   * - Gain de conversion :math:`K`
     -
     - DN/e⁻
   * - Bruit de lecture :math:`\sigma_{y,d}`
     -
     - DN, e⁻
   * - Courant d'obscurité (médiane, à la température notée)
     -
     - e⁻/s
   * - Signal de saturation, limite de linéarité à 1 %
     -
     - DN
   * - Dynamique
     -
     - dB
   * - Lumière parasite
     -
     - —
   * - Dérive sur 1 h, temps optimal de moyennage (Allan)
     -
     - %, s
   * - Réflectance et incertitude à 3 longueurs d'onde
     -
     - —
