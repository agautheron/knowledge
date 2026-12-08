Chapitre 2 · Systèmes de détection
==================================

.. admonition:: Objectifs
   :class: objectives

   - Distinguer détecteurs thermiques et quantiques, détecteurs de puissance
     et imageurs.
   - Relier sensibilité, rendement quantique et longueur d'onde de coupure
     d'un détecteur quantique.
   - Décrire les principales familles de détecteurs quantiques
     (photomultiplicateurs, photoconducteurs, photodiodes PIN et à
     avalanche).
   - Identifier les sources de bruit et comparer des détecteurs par leur NEP
     et leur détectivité spécifique.
   - Expliquer le fonctionnement et la limite de rendement d'une cellule
     solaire.

Diapositives du cours : `systèmes de détection <../slides/detecteurs/index.html>`__ et `détecteurs 2D <../slides/detecteurs-2d/index.html>`__.

.. note::

   Ce chapitre est adapté d'un contenu original de Riad Haidar.

Détecter la lumière
-------------------

Aux fréquences radio (~10\ :sup:`6` Hz), les capteurs sont assez rapides
pour mesurer l'amplitude et la phase du champ électromagnétique. Aux
fréquences optiques (~10\ :sup:`14` Hz), ils sont beaucoup trop lents : un
photodétecteur mesure la **valeur moyenne de l'énergie** reçue pendant son
temps d'intégration, c'est-à-dire un flux de photons.

La détection se fait en trois étapes :

1. **absorption** des photons (tous les capteurs fonctionnent par
   absorption) ;
2. l'absorption provoque soit une **élévation de température**, soit un
   **changement de l'état électronique** du matériau (voire une réaction
   chimique, comme en photographie argentique) ;
3. ce changement produit un **signal électrique**.

D'où deux familles de détecteurs :

.. list-table::
   :header-rows: 1

   * -
     - Détecteurs thermiques
     - Détecteurs quantiques (photoniques)
   * - Signal proportionnel à
     - la puissance absorbée
     - le nombre de photons absorbés
   * - Réponse spectrale
     - large, quasi plate
     - croît avec :math:`\lambda` jusqu'à la coupure
       :math:`\lambda_g`
   * - Exemples
     - thermocouple (effet Seebeck), détecteur pyroélectrique, bolomètre
     - photomultiplicateur, photoconducteur, photodiode, cellule
       photovoltaïque

Les microbolomètres non refroidis (oxyde de vanadium) ont permis des caméras
infrarouges à bas coût, utilisées pour la détection de mouvement, la mesure
de température, le comptage de personnes, la détection d'incendie ou de gaz.

Selon l'agencement des éléments sensibles, on distingue les détecteurs
**0D** (élément unique, télécommunications), **1D** (barrette, imagerie
satellitaire par balayage), **2D** (matrice, imagerie) et **3D** (matrice
avec mesure de distance, imagerie active). Lire des milliers de pixels à
cadence vidéo est difficile : c'est tout l'intérêt des architectures CCD et
CMOS.

Principes physiques des détecteurs quantiques
---------------------------------------------

Effet photoélectrique et absorption
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

L'**effet photoélectrique** désigne l'émission d'électrons par un matériau
éclairé (effet externe) et, par extension, la modification de ses
propriétés électriques : photoconductivité, effet photovoltaïque (effet
interne).

Dans un semi-conducteur, un photon est absorbé par une transition de bande à
bande, qui conserve l'énergie et la quantité de mouvement. Elle n'est
possible que si :math:`h\nu \ge E_g`, soit

.. math::

   \lambda \le \lambda_g = \frac{hc}{E_g}.

Dans un semi-conducteur à **gap indirect** (silicium), la transition exige
en plus un phonon, et l'absorption est plus faible près du gap qu'avec un
**gap direct** (III-V comme InP, InGaAs ; pérovskites).

.. admonition:: Loi d'absorption

   Le flux décroît exponentiellement dans le matériau (loi de Beer-Lambert) :

   .. math::

      \phi(x) = \phi(0)\,e^{-\alpha x}.

   La longueur d'absorption :math:`1/\alpha` est courte dans l'UV et le
   bleu, longue dans le rouge et l'infrarouge.

Le détecteur doit donc être assez épais pour absorber
(:math:`L \gtrsim 1/\alpha_{\min}`), mais les défauts cristallins provoquent
des recombinaisons : il faut collecter les charges avant qu'elles ne se
recombinent. Ces deux exigences sont contradictoires.

Caractéristiques
~~~~~~~~~~~~~~~~

.. admonition:: Sensibilité et rendement quantique

   La **sensibilité** :math:`R(\lambda)` (A/W) relie, près d'un point de
   fonctionnement, la variation du photocourant à celle du flux :
   :math:`\mathrm{d}I_{ph} = R(\lambda)\,\mathrm{d}F_e`.

   Le **rendement quantique** :math:`\eta(\lambda)` est la probabilité qu'un
   photon incident génère un électron collecté (:math:`\eta = 1` pour un
   détecteur parfait) :

   .. math::

      I_{ph} = \eta\,\frac{F_e}{h\nu}\,e
      \quad\Rightarrow\quad
      R(\lambda) = \frac{\eta\,e}{h\nu} = \frac{\eta\,e\,\lambda}{hc},
      \qquad \frac{e}{hc} \approx 0{,}8~\mu\mathrm{m}^{-1}.

   Pour un détecteur à gain interne :math:`g`, la sensibilité est
   multipliée par :math:`g`.

.. figure:: ../figures/oe_sensibilite.png
   :width: 70%

   Sensibilité d'un détecteur quantique idéal en fonction de la longueur
   d'onde, pour quelques rendements quantiques, et coupure du silicium.

.. admonition:: Exercice 2.1

   Quelle est la sensibilité maximale d'une photodiode en silicium
   (:math:`E_g = 1{,}12` eV) ? À quelle longueur d'onde est-elle atteinte ?

Pour une source à spectre large, de luminance spectrale
:math:`\mathrm{d}L_e/\mathrm{d}\lambda`, vue avec l'étendue :math:`G_d` :

.. math::

   I_{ph} = G_d\int_{\lambda_1}^{\lambda_2} R(\lambda)\,\frac{\mathrm{d}L_e}{\mathrm{d}\lambda}\,\mathrm{d}\lambda.

.. admonition:: Bande passante

   La **constante de temps** et la **bande passante équivalente** du
   détecteur se déduisent de sa réponse impulsionnelle :math:`H(t)` :

   .. math::

      \tau_d = \int\frac{H(t)}{\max H}\,\mathrm{d}t,
      \qquad
      \Delta\nu = \int_0^{\infty}\frac{|\mathrm{TF}(H)(\nu)|^2}{\max|\mathrm{TF}(H)|^2}\,\mathrm{d}\nu.

   Un détecteur qui intègre pendant :math:`T` a
   :math:`\Delta\nu = 1/(2T)` ; un détecteur de constante de temps
   :math:`\tau_d` a :math:`\Delta\nu = 1/(4\tau_d)`.

Familles de détecteurs quantiques
---------------------------------

Photomultiplicateurs
~~~~~~~~~~~~~~~~~~~~

Les tubes photomultiplicateurs exploitent l'**effet photoélectrique
externe** : les électrons arrachés à une photocathode sont multipliés par
une cascade de dynodes. Leur sensibilité est extrême : gain de 10\ :sup:`5`
ou plus, bruit thermique quasi nul. On les utilise pour les signaux très
faibles (scintillateurs, rayonnements ionisants) et en instrumentation
médicale (cytométrie en flux, gamma-caméras). Les **galettes de
microcanaux** (*micro-channel plates*, MCP) étendent ce principe à deux
dimensions.

Photoconducteurs
~~~~~~~~~~~~~~~~

La conductivité du matériau augmente sous éclairement. Si la recombinaison
est lente devant le temps de transit, chaque photon fait circuler plusieurs
charges : le photoconducteur a un **gain**, au prix d'une dynamique lente.
Intrinsèques ou extrinsèques (dopés, pour l'infrarouge), ils sont peu
coûteux, répandus et sensibles. En revanche, leur seuil de détection est
élevé, leur réponse non linéaire, leur bande passante limitée et leurs
performances dispersées.

Photodiodes
~~~~~~~~~~~

Une jonction PN polarisée en inverse sépare les paires électron-trou créées
dans la **zone de charge d'espace** (ZCE). Sa sensibilité est
:math:`R = \eta e/(h\nu)`.

Sa dynamique est limitée par la capacité de la jonction,
:math:`C = A_d\,\varepsilon_0\varepsilon_r/d`, où :math:`A_d` est l'aire
de la ZCE et :math:`d` sa largeur. Avec la résistance de charge, la
fréquence de coupure vaut :math:`f_c = 1/(2\pi R_c C)`. Pour augmenter la
bande passante, on élargit la ZCE.

- **Photodiode PIN** : une couche intrinsèque fixe la ZCE, que l'on peut
  élargir pour mieux absorber (:math:`\alpha w \gg 1`) et réduire la
  capacité. Les **hétérostructures** PIN évitent l'absorption hors de la
  ZCE.
- **Photodiode à avalanche (APD)** : une PIN sous fort champ, où les
  porteurs se multiplient par ionisation par impact. Le gain vaut
  :math:`M = 1/\big(1 - (V/V_B)^n\big)` et la sensibilité devient
  :math:`R = M\eta e/(h\nu)`.
- **SPAD** (*single-photon avalanche diode*) : une APD polarisée au-delà
  du claquage détecte des photons uniques. Elle sert au comptage de photons
  corrélé en temps (durée de vie de fluorescence, tomographie optique) et à
  la mesure de temps de vol (LiDAR, imagerie 3D). En matrice, elle forme des
  imageurs pour les très faibles flux ou les très hautes cadences.

L'alliage **HgCdTe**, dont la bande interdite est ajustable, couvre tout
l'infrarouge et sert aux détecteurs infrarouges de haute performance.

Sources de bruit
----------------

.. list-table::
   :header-rows: 1
   :widths: 25 20 55

   * - Bruit
     - Nature
     - Origine
   * - bruit de photon
     - optique
     - arrivée aléatoire des photons (statistique de Poisson)
   * - bruit de photoélectron
     - optique
     - conversion aléatoire, avec la probabilité :math:`\eta`
   * - bruit de gain
     - électronique
     - nombre aléatoire de porteurs créés par l'amplification interne
       (photoconducteur, APD)
   * - bruit de circuit
     - électronique
     - composants du circuit de lecture (résistances, transistors)

.. admonition:: Bruit de grenaille

   Lié au caractère discret des charges, il ne dépend que du courant moyen :

   .. math::

      \sigma_{I}^2 = G\cdot 2e\,\langle I\rangle\,\Delta\nu,

   avec :math:`G = 1` pour une photodiode et un facteur qui dépend du gain
   pour un photoconducteur ou une APD.

.. admonition:: Bruit thermique (Johnson)

   L'agitation thermique des électrons dans une résistance :math:`R`
   produit :math:`\sigma_{I,J}^2 = 4k_BT\,\Delta\nu/R`.

Le **bruit en 1/f** (*flicker*) dépend fortement de la technologie
(croissance, dopage, dépôts, polissage) et domine aux basses fréquences. Les
sources de bruit indépendantes s'**ajoutent quadratiquement**, en tenant
compte du photocourant, du courant d'obscurité :math:`I_d` et du courant de
fond :math:`I_{bg}` :

.. math::

   \sigma_I^2 = \Big[G\cdot 2e\,\langle I_{ph} + I_d + I_{bg}\rangle + \frac{4k_BT}{R}\Big]\Delta\nu.

Toutes ces contributions croissent avec la bande passante.

Critères de performance
-----------------------

.. admonition:: NEP et détectivité

   - La **puissance équivalente de bruit** (NEP) est la puissance de signal
     qui donne un SNR égal à 1 :
     :math:`R\cdot\mathrm{NEP} = \sigma_I`. Un détecteur est d'autant
     meilleur que sa NEP est faible.
   - La **détectivité** vaut :math:`D = 1/\mathrm{NEP}` (W\ :sup:`-1`).
   - La NEP dépend de la bande passante et de l'aire du détecteur :
     :math:`\mathrm{NEP} = \mathrm{NEP}_0\sqrt{\Delta\nu}\sqrt{A_d}`. Pour
     comparer des détecteurs, on utilise la **détectivité spécifique**

     .. math::

        D^* = \frac{\sqrt{A_d\,\Delta\nu}}{\mathrm{NEP}}
        \quad (\mathrm{cm}\cdot\mathrm{Hz}^{1/2}\cdot\mathrm{W}^{-1}).

.. admonition:: Exercice 2.2

   Une photodiode a une sensibilité de 0,5 A/W, un courant d'obscurité de
   1 nA et une résistance de charge de 1 MΩ à 300 K. Pour une bande passante
   de 1 kHz, calculer les contributions du bruit de grenaille et du bruit
   thermique. Laquelle domine ? En déduire la NEP.

La cellule solaire
------------------

La première « batterie solaire » en silicium a été présentée par les Bell
Labs en 1954 (G. Pearson, D. Chapin, C. Fuller) ; le satellite Vanguard 1
(1958) fut le premier à utiliser des cellules photovoltaïques.

Un photodétecteur utilise un **champ électrique externe** pour séparer les
paires électron-trou. Une cellule solaire fonctionne **sans polarisation**
: la jonction PN (ou l'hétérostructure) collecte sélectivement les électrons
d'un côté et les trous de l'autre. Le matériau doit absorber toute la
lumière (:math:`L \gtrsim 1/\alpha_{\min}`) et comporter le moins de défauts
possible pour que la longueur de diffusion des porteurs (100 à 300 µm dans
le silicium monocristallin) dépasse l'épaisseur. Les **contacts** jouent un
rôle crucial : une vitesse de recombinaison de surface élevée dégrade la
réponse spectrale.

.. admonition:: Rendement de conversion

   Sous un éclairement :math:`E` (W·m\ :sup:`-2`), le rendement est

   .. math::

      \mathrm{PCE} = \frac{J_m V_m}{E} = \frac{FF\cdot J_{sc}V_{oc}}{E},

   où :math:`J_{sc}` est la densité de courant de court-circuit,
   :math:`V_{oc}` la tension de circuit ouvert, :math:`FF` le facteur de
   forme et :math:`(J_m, V_m)` le point de puissance maximale.

Le Soleil rayonne approximativement comme un corps noir à 5900 K. Les
photons d'énergie inférieure à :math:`E_g` ne sont pas absorbés ; ceux
d'énergie supérieure perdent leur excédent en chaleur (thermalisation). Ce
compromis fixe la **limite de Shockley-Queisser**, d'environ 33 % pour une
simple jonction, maximale vers :math:`E_g \approx 1{,}3` eV. Les cellules
**multijonctions** empilent plusieurs bandes interdites pour dépasser cette
limite.

.. figure:: ../figures/oe_spectre_solaire.png
   :width: 80%

   Spectre d'un corps noir à 5900 K (en énergie de photon) et fraction
   utilisable par une cellule en silicium : les photons sous le gap (en
   rouge) sont perdus ; au-dessus du gap, seule l'énergie :math:`E_g` de
   chaque photon est utile (en bleu), l'excédent est thermalisé (en
   orange).

.. admonition:: Exercice 2.3

   À partir du spectre du corps noir, expliquer qualitativement pourquoi le
   rendement d'une cellule à simple jonction présente un maximum en fonction
   de :math:`E_g`.

.. admonition:: À retenir

   - Détecteur thermique : signal proportionnel à la puissance ; détecteur
     quantique : signal proportionnel au nombre de photons, coupure à
     :math:`\lambda_g = hc/E_g`.
   - :math:`R(\lambda) = \eta e\lambda/(hc)`, multipliée par le gain pour un
     photoconducteur ou une APD.
   - Les bruits indépendants s'ajoutent quadratiquement ; la détectivité
     spécifique :math:`D^*` permet de comparer les détecteurs.
