Calibration spectrale d'un spectromètre
=======================================

Objet
-----

Établir la relation entre le numéro de pixel :math:`p` et la longueur
d'onde :math:`\lambda`, mesurer la résolution spectrale, et vérifier le
résultat avec une raie indépendante. La fiche couvre :

- le **spectromètre compact fibré** (réseau fixe, barrette de 1024 à 4096
  pixels), cas principal ;
- le **spectrographe imageur** (réseau tournant, caméra 2D), en variante ;
- le **contrôle par laser de référence**.

Elle ne traite pas l'étalonnage **radiométrique** (réponse absolue en
W nm\ :sup:`-1` par coup), qui demande une source étalonnée en
éclairement ou en luminance. Pour caractériser le **bruit**, aucune de ces
deux calibrations n'est nécessaire (:doc:`/bruit_acquisition/06_protocole`).

Principe
--------

Le réseau envoie chaque longueur d'onde sur un pixel ; la relation est
lisse mais pas linéaire (équation du réseau, aberrations). On la décrit
par un polynôme :

.. math::

   \lambda(p) = c_0 + c_1 p + c_2 p^2 + c_3 p^3,

que le fabricant a mesuré et stocké dans la mémoire du spectromètre. Ces
coefficients vieillissent : chocs, changement de température, démontage
de la fente ou de la fibre décalent les raies de quelques dixièmes de
nanomètre. On les remesure avec des **raies dont la longueur d'onde est
connue à mieux que 1 pm** : celles d'une lampe à décharge.

.. figure:: figures/mop_montage_spectro.png
   :width: 100%
   :align: center

   Montage. La lampe à raies (ou le laser de contrôle) éclaire un
   diffuseur ou une densité neutre devant la fibre ; le spectromètre
   disperse la lumière sur la barrette. Le polynôme relie le pixel
   :math:`p` à :math:`\lambda`.

Quelle source ?
---------------

.. list-table::
   :header-rows: 1
   :widths: 25 30 45

   * - Source
     - Raies utiles (nm, dans l'air)
     - Remarques
   * - Lampe Hg-Ar (« crayon » ou fibrée)
     - Hg : 253.652, 296.728, 365.015, 404.656, 435.833, 546.074,
       576.960, 579.066 ; Ar : 696.543 à 922.450
     - couvre 250 à 950 nm : la source de référence des spectromètres
       compacts ; l'argon met 1 à 2 min à se stabiliser, le mercure
       5 min [Sansonetti1996]_
   * - Lampe Ne, Kr, Xe
     - Ne : 585 à 750 ; Kr, Xe : 760 à 1000
     - complètent l'infrarouge proche ; utiles pour un réseau à haute
       résolution centré dans le rouge
   * - Laser He-Ne
     - 632.816
     - raie unique, connue à :math:`10^{-6}` près : **contrôle** idéal,
       pas assez de raies pour un ajustement
   * - Diode laser stabilisée, laser DPSS
     - 405, 532, 785… (nominal)
     - longueur d'onde connue à 0.1 à 1 nm seulement, sauf mesure au
       lambdamètre : contrôle de résolution, pas d'exactitude

.. important::

   **Air ou vide.** Les tables donnent les longueurs d'onde dans l'air
   (:math:`\lambda > 200` nm) ou dans le vide. L'écart vaut
   :math:`(n_{\text{air}} - 1)\lambda \approx 2.8\times 10^{-4}\lambda`,
   soit 0.175 nm pour le He-Ne (632.816 nm dans l'air, 632.991 nm dans le
   vide) [Ciddor1996]_. Les spectromètres usuels affichent des longueurs
   d'onde **dans l'air** : utilisez la même convention partout, et
   notez-la sur la fiche.

Matériel
--------

- Spectromètre, fibre d'entrée (celle qui servira aux mesures : changer
  de fibre peut décaler les raies), logiciel donnant les comptes bruts.
- Lampe Hg-Ar avec son alimentation ; densité neutre ou diffuseur si la
  lampe sature le spectromètre.
- Bouchon opaque pour l'obscurité.
- Laser He-Ne (ou autre raie connue) et diffuseur, pour le contrôle.
- Thermomètre (température du banc) ; tableau des raies (ci-dessus ou
  ``calib_spectrale.py``).

Sécurité
--------

- La lampe Hg-Ar émet de l'**UV-C** (253.7 nm) : ne pas la regarder,
  porter des lunettes anti-UV si l'ampoule est nue, ne pas exposer la
  peau.
- L'ampoule chauffe : laisser refroidir avant de la manipuler.
- Le laser He-Ne de contrôle est de classe 2 ou 3R : ne pas regarder le
  faisceau, l'envoyer sur un diffuseur.

Mode opératoire : spectromètre fibré compact
--------------------------------------------

1. **Mise en température.** Allumer le spectromètre 30 min avant,
   la lampe 5 min avant (le mercure doit être entièrement vaporisé).
2. **Noter la configuration** : modèle, numéro de série, fente, réseau,
   fibre, température, coefficients :math:`c_0 \dots c_3` en mémoire
   (ils servent à identifier les raies).
3. **Désactiver les corrections** : lissage, moyennage interne, correction
   de non-linéarité ; garder la correction d'obscurité **désactivée**.
4. **Obscurité.** Fibre bouchée, même temps d'intégration que la lampe,
   :math:`N = 50` spectres moyennés.
5. **Lampe.** Placer la fibre devant la lampe (ou la connecter). Régler le
   temps d'intégration pour que **la raie la plus intense** (546.07 nm en
   général) atteigne 60 à 80 % de la saturation. Les raies faibles
   seront alors à quelques centaines de coups : moyenner :math:`N = 50`
   spectres.
6. **Vérifier la saturation** : aucun pixel au-dessus de 95 % du maximum.
   Si l'on veut aussi les raies faibles, faire une seconde acquisition à
   un temps plus long et **ne garder** de celle-ci que les raies non
   saturées.
7. **Contrôle.** Remplacer la lampe par le laser He-Ne sur un diffuseur,
   même fibre, :math:`N = 50` spectres, plus une obscurité.
8. **Enregistrer** les spectres moyens (une colonne par pixel) en CSV :
   ``lampe.csv``, ``noir.csv``, ``helium_neon.csv``.
9. **Analyser** avec ``calib_spectrale`` (ci-dessous) ; reporter les
   résultats sur la fiche.
10. **Écrire** les nouveaux coefficients dans le spectromètre (ou dans le
    fichier de traitement) **seulement** si les critères d'acceptation
    sont remplis, et garder les anciens sur la fiche.

Variante : spectrographe imageur
--------------------------------

Un spectrographe imageur (Czerny-Turner de 150 à 500 mm de focale, réseau
tournant, caméra CCD ou sCMOS) se calibre de la même façon, avec trois
différences.

1. **Une calibration par position du réseau.** La relation
   :math:`\lambda(p)` dépend de la longueur d'onde centrale choisie et du
   réseau. Calibrer **chaque configuration utilisée** ; la calibration
   « automatique » du logiciel, qui extrapole à partir d'une seule
   position, se trompe de 0.1 à 1 nm.
2. **Jeu mécanique de la tourelle.** Le réseau revient à une position un
   peu différente selon le sens de rotation. Toujours **approcher la
   position dans le même sens** (par exemple depuis les petites longueurs
   d'onde), et vérifier la reproductibilité : trois allers-retours
   donnent des positions de raie identiques à mieux que 0.1 pixel.
3. **Courbure des raies le long de la fente.** L'image d'une raie n'est
   pas une droite sur le capteur (*smile*) : sa position varie de
   quelques pixels entre le centre et le bord de la fente. Soit l'on
   utilise une seule bande de lignes (*binning* vertical restreint), soit
   l'on calibre **chaque bande** séparément.

Le reste suit les étapes 1 à 10. Avec une bande spectrale étroite (20 à
50 nm), il n'y a souvent que deux à quatre raies : on se limite alors à
un polynôme de degré 1 ou 2, et on ajoute une lampe (Ne, Kr) pour avoir
plus de raies.

Analyse
-------

Le script :

1. soustrait l'obscurité et le fond continu, puis détecte les pics au-dessus de
   :math:`10\,\sigma` ;
2. localise chaque pic au sous-pixel (sommet d'une gaussienne passant par
   les trois pixels les plus hauts) et mesure sa largeur à mi-hauteur ;
3. identifie les raies grâce aux coefficients nominaux, en **rejetant**
   les pics saturés et les raies mélangées (une autre raie du catalogue à
   moins de deux largeurs) ;
4. ajuste le polynôme et choisit son degré par **validation croisée** :
   on retire une raie, on ajuste sur les autres, on la prédit ;
5. compare la raie du He-Ne à 632.816 nm.

.. figure:: figures/mop_spectre_hgar.png
   :width: 100%
   :align: center

   Spectre Hg-Ar simulé (2048 pixels, résolution 1.2 nm). Triangles :
   raies retenues ; croix : pics rejetés (doublet Hg à 577/579 nm et
   raies d'argon trop proches les unes des autres). Tirets : seuil de
   détection.

.. figure:: figures/mop_residus.png
   :width: 100%
   :align: center

   À gauche, résidus :math:`\lambda_{\text{NIST}} - \lambda(p)` pour des
   polynômes de degré 1 à 3. À droite, erreur de prédiction en validation
   croisée : elle cesse de diminuer au degré 3, qui est retenu.

Sur les données simulées, le script donne :

.. code-block:: text

   pics détectés : 30, raies retenues : 23, saturés : 0
   validation croisée (nm) : {1: 5.4354, 2: 0.2716, 3: 0.0258, 4: 0.0249}
   degré retenu : 3
   résidus : écart quadratique moyen 22.1 pm, max 71.5 pm
   résolution (FWHM) : 1.25 nm (de 1.17 à 1.31)
   contrôle He-Ne : écart -1.3 pm

Les 22 pm d'écart quadratique moyen représentent 0.05 pixel : c'est la
précision typique du pointé d'une raie à fort rapport signal sur bruit.
L'écart au polynôme vrai est encore plus petit (11 pm au plus sur la
barrette), car l'ajustement moyenne les erreurs de pointé.

.. tab:: Python

   :download:`calib_spectrale.py <scripts/calib_spectrale.py>`

   .. literalinclude:: scripts/calib_spectrale.py
      :language: python

.. tab:: MATLAB

   :download:`calib_spectrale.m <scripts/calib_spectrale.m>`

   .. literalinclude:: scripts/calib_spectrale.m
      :language: matlab

Résolution
~~~~~~~~~~

La largeur à mi-hauteur d'une raie isolée **est** la résolution
:math:`\delta\lambda` du spectromètre (la largeur naturelle des raies
d'une lampe basse pression est de quelques picomètres). Elle dépend de la
fente (ou du cœur de la fibre), du réseau et de la position sur la
barrette. Le doublet du mercure à 576.96 et 579.07 nm (2.1 nm d'écart)
est un test visuel commode.

.. figure:: figures/mop_resolution.png
   :width: 70%
   :align: center

   Doublet Hg 576.96 / 579.07 nm vu avec trois résolutions. Au-delà de
   2 nm environ, il ne forme plus qu'un pic, que l'identification doit
   rejeter.

Pièges
------

- **Ordre 2.** Sans filtre de tri des ordres, une raie UV réapparaît au
  double de sa longueur d'onde : 253.65 nm à 507.30 nm, 365.02 nm à
  730.03 nm, 404.66 nm à 809.31 nm. Ces pics « fantômes » ne sont pas
  dans le catalogue ; s'ils tombent près d'une vraie raie, ils faussent
  son pointé.
- **Saturation.** Une raie saturée a un sommet plat : son centre est
  biaisé vers le flanc le plus raide. Le script la rejette.
- **Mélanges.** Deux raies plus proches que :math:`2\,\delta\lambda`
  forment un pic unique au barycentre de leurs intensités, qui varient
  d'une lampe à l'autre. Les retirer.
- **Peu de raies aux extrémités.** Le polynôme de degré 3 extrapole mal :
  ne pas faire confiance à la calibration au-delà de la première et de la
  dernière raie retenues.
- **Température.** Un écart de 10 °C décale les raies de 0.05 à 0.3 nm sur
  un spectromètre compact. Calibrer à la température d'usage.

Critères d'acceptation
----------------------

- Au moins 8 raies retenues, réparties sur toute la gamme utile (pour un
  polynôme de degré 3).
- Écart quadratique moyen des résidus inférieur à 0.1 pixel, aucun
  résidu supérieur à 0.3 pixel.
- Erreur de validation croisée du degré retenu inférieure à 1.5 fois
  l'écart quadratique moyen des résidus (sinon, le polynôme suit le
  bruit).
- Raie de contrôle (He-Ne) à moins de 0.1 pixel de sa valeur.
- Résolution conforme à la notice (fente, réseau) à 20 % près.

Fiche de résultats
------------------

.. list-table::
   :header-rows: 1
   :widths: 50 25 25

   * - Grandeur
     - Valeur
     - Unité
   * - Spectromètre, numéro de série, fente, réseau, fibre
     -
     -
   * - Date, opérateur, température du banc
     -
     - °C
   * - Lampe, temps d'intégration, nombre de spectres moyennés
     -
     - ms
   * - Coefficients en mémoire :math:`c_0 \dots c_3` (avant)
     -
     - nm, nm/pixel…
   * - Nombre de raies retenues, gamme couverte
     -
     - nm
   * - Degré retenu, erreur de validation croisée
     -
     - pm
   * - Nouveaux coefficients :math:`c_0 \dots c_3`
     -
     - nm, nm/pixel…
   * - Écart quadratique moyen et maximum des résidus
     -
     - pm, pixel
   * - Résolution (médiane, min, max)
     -
     - nm
   * - Écart de la raie de contrôle (He-Ne)
     -
     - pm
   * - Convention de longueur d'onde (air ou vide)
     -
     -
   * - Critères remplis ? Coefficients écrits dans l'instrument ?
     -
     -

Exercices
---------

Exercice 1.1 · Un pic inconnu
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Avec une lampe Hg-Ar, sans filtre, un spectromètre 200–1000 nm montre un
pic faible à 507.3 nm qui n'est dans aucune table. D'où vient-il, et
faut-il l'utiliser pour la calibration ?

.. solution::

   C'est la raie Hg à 253.652 nm diffractée à l'ordre 2 : le réseau
   l'envoie au même angle que :math:`2 \times 253.652 = 507.304` nm à
   l'ordre 1. On peut l'utiliser à condition de lui attribuer
   507.304 nm, mais c'est risqué : un filtre d'ordre (ou un revêtement
   sur la barrette) l'atténue de façon variable. Mieux vaut l'exclure.

Exercice 1.2 · Air ou vide
~~~~~~~~~~~~~~~~~~~~~~~~~~

On calibre avec des longueurs d'onde dans le vide, puis on mesure la
raie du He-Ne avec un logiciel qui l'attend dans l'air. Quel écart
trouve-t-on, et en pixels pour une dispersion de 0.43 nm/pixel ?

.. solution::

   :math:`\lambda_{\text{vac}} - \lambda_{\text{air}} = (n-1)\lambda
   \approx 2.77\times 10^{-4} \times 632.8 = 0.175` nm, soit
   0.4 pixel : quatre fois le critère d'acceptation. L'écart, presque
   proportionnel à :math:`\lambda`, ressemble à une erreur sur
   :math:`c_1` et passe inaperçu sans raie de contrôle dans la bonne
   convention.

Références
----------

.. [Sansonetti1996] C. J. Sansonetti, M. L. Salit et J. Reader,
   “Wavelengths of spectral lines in mercury pencil lamps”, *Applied
   Optics* **35**, 74–77 (1996).
.. [Ciddor1996] P. E. Ciddor, “Refractive index of air: new equations
   for the visible and near infrared”, *Applied Optics* **35**,
   1566–1573 (1996).
