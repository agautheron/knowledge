4 · Détecteurs à gain : PMT, APD, EMCCD, SPAD
=============================================

.. admonition:: Objectifs
   :class: objectives

   - Comprendre pourquoi un gain interne rend le bruit de lecture
     négligeable, et ce qu'il coûte : le facteur d'excès de bruit.
   - Comparer CCD, EMCCD et PMT selon le flux.
   - Décrire le comptage de photons : coups d'obscurité, temps mort,
     *afterpulsing*, et corriger les pertes de comptage.

Pourquoi un gain interne ?
--------------------------

Au :doc:`01_modele`, on a vu qu'à faible flux le bruit d'obscurité impose
un seuil de détection de l'ordre de :math:`\sigma_d/\eta` photons. Pour
détecter quelques photons, il faut donc **amplifier le signal avant qu'il
ne rencontre le bruit de lecture**. C'est le rôle d'un gain interne
:math:`G` : dans un photomultiplicateur (PMT), chaque photoélectron
déclenche une cascade d'électrons secondaires sur des dynodes ; dans une
photodiode à avalanche (APD), chaque porteur crée de nouvelles paires par
ionisation par impact ; dans un EMCCD, la charge traverse un registre de
multiplication de plusieurs centaines d'étages.

Ramené à l'entrée, le bruit de lecture devient :math:`\sigma_r/G` : avec
:math:`G = 1000`, un bruit de lecture de 50 e⁻ devient 0.05 e⁻,
négligeable même pour un seul photon.

Le facteur d'excès de bruit
---------------------------

Le gain n'est pas fixe : le nombre d'électrons produits par un
photoélectron est lui-même aléatoire. Cette fluctuation supplémentaire
s'ajoute au bruit de Poisson. On la décrit par le **facteur d'excès de
bruit** :math:`F^2`, défini à partir des variances en entrée
(:math:`\sigma_e^2`, en électrons primaires) et en sortie
(:math:`\sigma_y^2`) du multiplicateur :

.. math::

   \sigma_y^2 = G^2\,F^2\,\sigma_e^2,
   \qquad F^2 = 1 + \frac{\sigma_G^2}{\langle G\rangle^2} .

Pour un signal poissonien de :math:`\eta\mu_p` électrons, avec des
électrons d'obscurité :math:`\mu_d` et un bruit de lecture
:math:`\sigma_r` (après gain), le rapport signal sur bruit devient

.. math::

   \text{SNR} = \frac{\eta\,\mu_p}{\sqrt{F^2\,(\eta\mu_p + \mu_d)
   + \sigma_r^2/G^2}} .

Le gain supprime le bruit de lecture, mais **multiplie le bruit de
photons par** :math:`F`. À fort flux, un détecteur à gain est donc
**moins bon** qu'un détecteur sans gain de même rendement quantique.

.. list-table::
   :header-rows: 1
   :widths: 25 25 50

   * - Détecteur
     - :math:`F^2` typique
     - Remarque
   * - PMT
     - 1.1 à 1.5
     - :math:`F^2 \approx \delta/(\delta-1)`, :math:`\delta` gain de la
       première dynode
   * - APD silicium
     - 2 à 5
     - croît avec le gain :math:`M`
   * - APD InGaAs
     - 5 à 20
     - rapport d'ionisation défavorable
   * - EMCCD
     - 2
     - limite à fort gain, quel que soit :math:`G`

Pour une APD, la théorie de McIntyre donne

.. math::

   F^2(M) = kM + (1-k)\left(2 - \frac1M\right),

où :math:`k` est le rapport des coefficients d'ionisation des trous et des
électrons (environ 0.02 pour le silicium, 0.5 pour l'InGaAs). Le bruit
d'excès croissant avec :math:`M`, il existe un **gain optimal**, au-delà
duquel l'augmentation de :math:`F^2` coûte plus que la réduction du bruit
de l'amplificateur.

Pour un EMCCD, la multiplication est faite de centaines d'étages à
faible probabilité d'ionisation, et :math:`F^2` tend vers 2 : **tout se
passe comme si le rendement quantique était divisé par deux**.

Quel détecteur choisir ?
~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: figures/bru_gain.png
   :width: 85%
   :align: center

   Rapport signal sur bruit de trois détecteurs en fonction du nombre de
   photons par pixel : CCD de bon rendement quantique et de bruit de
   lecture 10 e⁻ ; EMCCD de même rendement quantique, avec un gain de
   1000 et :math:`F^2 = 2` ; PMT de rendement quantique 0.25 et
   :math:`F^2 = 1.3`. La droite en pointillés est la limite idéale
   :math:`\sqrt{\mu_p}`. La verticale marque le croisement des courbes CCD
   et EMCCD, à :math:`\eta\mu_p = \sigma_r^2`.

La figure montre trois régimes :

- **à très faible flux**, quelques photons par pixel, l'EMCCD est
  imbattable ; le PMT, au faible rendement quantique, suit ;
- **le croisement** entre CCD et EMCCD a lieu quand le bruit de photons
  doublé égale bruit de photons plus bruit de lecture :
  :math:`2\eta\mu_p = \eta\mu_p + \sigma_r^2`, soit
  :math:`\eta\mu_p = \sigma_r^2` (100 photoélectrons ici) ;
- **à fort flux**, le CCD l'emporte d'un facteur :math:`\sqrt2`.

Un sCMOS récent, avec un bruit de lecture de 1 à 1.5 e⁻, déplace le
croisement vers quelques photoélectrons : l'EMCCD ne garde l'avantage
qu'au niveau du photon unique.

Le comptage de photons
----------------------

Quand le gain est assez grand pour que chaque photoélectron produise une
impulsion bien au-dessus du bruit, on peut **compter les impulsions** au
lieu de mesurer une charge. Un discriminateur élimine les impulsions trop
faibles (bruit électronique) et la dispersion du gain n'a plus
d'importance : **le facteur d'excès disparaît**, :math:`F^2 = 1`. C'est le
principe des PMT en mode comptage, des **SPAD** (*single-photon avalanche
diodes*, APD polarisées au-delà de la tension de claquage, en mode
Geiger) et du mode « comptage de photons » des EMCCD.

Le nombre de coups suit alors une loi de Poisson. Pour un flux
:math:`\Phi` (photons/s), un rendement de détection :math:`\eta` et un
taux de coups d'obscurité :math:`\text{DCR}`, pendant un temps
:math:`t` :

.. math::

   \text{SNR} = \frac{\eta\,\Phi\,t}{\sqrt{\eta\,\Phi\,t + \text{DCR}\;t}} .

Si l'on soustrait une mesure d'obscurité de même durée, son propre bruit
s'ajoute : remplacer :math:`\text{DCR}` par :math:`2\,\text{DCR}`.

Les défauts du comptage
~~~~~~~~~~~~~~~~~~~~~~~

**Coups d'obscurité.** Émission thermique de la photocathode (PMT) ou
génération thermique dans la jonction (SPAD), de quelques coups à
quelques milliers de coups par seconde. Ils diminuent fortement avec le
refroidissement.

**Temps mort.** Après chaque détection, le détecteur ou l'électronique
est aveugle pendant un temps :math:`\tau` (de 20 ns à 100 ns pour un SPAD
avec extinction active). Le taux mesuré :math:`m` est inférieur au taux
vrai :math:`n`. Deux modèles encadrent le comportement réel :

.. math::

   m = \frac{n}{1 + n\tau}\quad\text{(non paralysable)},
   \qquad
   m = n\,e^{-n\tau}\quad\text{(paralysable)} .

.. figure:: figures/bru_comptage.png
   :width: 85%
   :align: center

   Taux mesuré en fonction du taux vrai pour un temps mort de 50 ns. En
   non paralysable, le taux sature à :math:`1/\tau` ; en paralysable, il
   passe par un maximum en :math:`n = 1/\tau` puis s'effondre : un même
   taux mesuré correspond alors à deux taux vrais.

Le modèle non paralysable s'inverse simplement,
:math:`n = m/(1 - m\tau)`. La correction devient incertaine dès que
:math:`m\tau` dépasse quelques dizaines de pourcents : on limite le taux
de comptage à environ 10 % de :math:`1/\tau` (perte de 10 %). Le temps
mort rend aussi la statistique **sous-poissonienne** : la variance du
nombre de coups est réduite d'un facteur environ :math:`(1-m\tau)^2`.

**Afterpulsing.** Une avalanche peut piéger des porteurs qui sont libérés
plus tard et déclenchent une fausse détection, quelques centaines de
nanosecondes après la vraie. Ces coups sont **corrélés** au signal : ils
augmentent la variance au-delà du bruit de Poisson et faussent les
mesures de corrélation temporelle. Leur probabilité, de 0.1 à quelques
pourcents, se mesure sur l'histogramme des intervalles entre coups.

**Diaphonie** (*crosstalk*). Dans une matrice de SPAD (SiPM), une
avalanche émet des photons qui déclenchent les pixels voisins : un photon
produit parfois deux ou trois coups. Cela se traduit, là aussi, par un
facteur d'excès effectif supérieur à 1.

Exercices
---------

Exercice 4.1 · EMCCD ou CCD ?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Une caméra EMCCD (:math:`\eta = 0.9`, :math:`\sigma_r = 40` e⁻ à la
vitesse de lecture utilisée) peut fonctionner avec ou sans multiplication.
Avec multiplication, :math:`G = 300` et :math:`F^2 = 2`.

1. Calculer le SNR avec et sans multiplication pour 10, 1000 et 100 000
   photons par pixel (on néglige le courant d'obscurité).
2. Au-delà de quel flux faut-il désactiver la multiplication ?

.. solution::

   1. Sans multiplication : :math:`\text{SNR} = 0.9\mu_p/\sqrt{0.9\mu_p +
      1600}`, soit 0.22, 18.0 et 297. Avec : :math:`0.9\mu_p/\sqrt{1.8\mu_p
      + 0.018}`, soit 2.1, 21.2 et 212.
   2. Croisement pour :math:`0.9\mu_p = 1600 - 0.018 \approx 1600`, soit
      environ 1800 photons. On remarque qu'à 1000 photons l'avantage de la
      multiplication n'est plus que de 18 %.

Exercice 4.2 · Gain optimal d'une APD
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Une APD silicium (:math:`k = 0.02`) reçoit un photocourant primaire de
1 nA. Elle est suivie d'un amplificateur dont le bruit ramené en entrée
vaut :math:`2\ \text{pA}/\sqrt{\text{Hz}}`.

1. Écrire le SNR (dans 1 Hz) en fonction de :math:`M`.
2. Calculer le SNR pour :math:`M = 1, 10, 50, 100, 300`. Conclure.

.. solution::

   1. Signal :math:`M I_0`, bruit
      :math:`\sqrt{2qI_0 M^2 F^2(M) + i_a^2}` :
      :math:`\text{SNR} = I_0/\sqrt{2qI_0F^2(M) + i_a^2/M^2}`.
   2. :math:`2qI_0 = 3.2\times10^{-28}\ \text{A}^2/\text{Hz}`,
      :math:`i_a^2 = 4\times10^{-24}\ \text{A}^2/\text{Hz}`.

      - :math:`M = 1` : :math:`F^2 = 1.0`, SNR = 500 ;
      - :math:`M = 10` : :math:`F^2 = 2.06`, SNR = 4 960 ;
      - :math:`M = 50` : :math:`F^2 = 2.94`, SNR = 19 800 ;
      - :math:`M = 100` : :math:`F^2 = 3.95`, SNR = 24 500 ;
      - :math:`M = 300` : :math:`F^2 = 7.96`, SNR = 19 600.

      Le SNR est maximal vers :math:`M \approx 100` : au-delà, le bruit
      d'excès l'emporte. Le gain optimal augmente quand le bruit de
      l'amplificateur augmente.

Exercice 4.3 · Correction du temps mort
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Un SPAD de temps mort 50 ns (non paralysable) mesure
:math:`2\times10^6` coups/s, dont 500 coups/s d'obscurité.

1. Calculer le taux vrai et la perte relative.
2. On mesure pendant 10 ms. Calculer le SNR, en tenant compte de la
   statistique sous-poissonienne.

.. solution::

   1. :math:`m\tau = 0.1`, donc :math:`n = 2\times10^6/0.9 = 2.22\times10^6`
      coups/s : 10 % de perte. Les coups d'obscurité sont négligeables.
   2. :math:`N = 2\times10^4` coups mesurés, de variance
      :math:`(1 - 0.1)^2 \times 2\times10^4 = 1.62\times10^4`, soit un
      écart-type de 127 et un SNR de 157 (contre 141 pour une statistique
      de Poisson). Le taux corrigé a la même incertitude relative.
