1 · Modéliser le bruit
======================

.. admonition:: Objectifs
   :class: objectives

   - Décrire un bruit par sa moyenne, sa variance et sa densité spectrale.
   - Additionner des bruits indépendants et repérer le terme dominant.
   - Distinguer bruit temporel et bruit spatial fixe.
   - Écrire le modèle linéaire EMVA 1288 et en déduire le rapport signal
     sur bruit, la dynamique et le seuil de détection.

Le bruit est une variable aléatoire
-----------------------------------

Prenons une caméra qui regarde une scène parfaitement stable, et notons
:math:`y` la valeur d'un pixel. D'une image à l'autre, :math:`y` change :
c'est une **variable aléatoire**. Deux nombres suffisent la plupart du
temps à la décrire :

- sa **moyenne** :math:`\mu_y = \langle y\rangle`, qui porte l'information
  utile (le *signal*) ;
- sa **variance** :math:`\sigma_y^2 = \langle (y-\mu_y)^2\rangle`, dont la
  racine :math:`\sigma_y` est le *bruit*.

On les estime à partir de :math:`N` mesures :math:`y_1, \dots, y_N` :

.. math::

   \hat\mu_y = \frac{1}{N}\sum_{k=1}^N y_k, \qquad
   \hat\sigma_y^2 = \frac{1}{N-1}\sum_{k=1}^N (y_k-\hat\mu_y)^2 .

Ces estimateurs sont eux-mêmes incertains. L'écart-type de la moyenne vaut
:math:`\sigma_y/\sqrt{N}` : moyenner :math:`N` mesures indépendantes
divise le bruit par :math:`\sqrt N`. La variance estimée a une incertitude
relative d'environ :math:`\sqrt{2/(N-1)}` : avec 2 images, une variance
n'est connue qu'à 100 % près ; il faut **beaucoup de pixels** ou beaucoup
d'images pour la mesurer à quelques pourcents.

Addition quadratique
~~~~~~~~~~~~~~~~~~~~

Si le signal est la somme de contributions **indépendantes**,
:math:`y = a + b + c`, alors leurs variances s'ajoutent :

.. math::

   \sigma_y^2 = \sigma_a^2 + \sigma_b^2 + \sigma_c^2 .

Ce sont les **variances** qui s'additionnent, pas les écarts-types. Une
conséquence pratique très importante : un terme deux fois plus petit que
le terme dominant n'augmente le bruit total que de 12 %
(:math:`\sqrt{1+1/4} = 1.12`). Il est donc inutile d'améliorer une source
de bruit qui n'est pas dominante.

Si :math:`y = G\,x`, alors :math:`\sigma_y = G\,\sigma_x` : un gain
multiplie le bruit comme le signal. Pour comparer des bruits, il faut
donc les ramener **au même point de la chaîne**, en général à l'entrée
(en photons, électrons ou ampères).

Bruit temporel et bruit spatial
-------------------------------

Sur un capteur d'image, il faut distinguer deux types de fluctuations :

- le **bruit temporel** : la valeur d'un pixel donné change d'une image à
  l'autre ;
- le **bruit spatial**, ou **bruit fixe** (*fixed pattern noise*, FPN) :
  deux pixels éclairés de la même façon ne donnent pas la même valeur
  moyenne. Ce motif est identique d'une image à l'autre.

.. figure:: figures/bru_temporel_spatial.png
   :width: 100%
   :align: center

   Une image d'obscurité (à gauche) mélange les deux types de bruit. La
   moyenne de nombreuses images (au centre) fait disparaître le bruit
   temporel et révèle le bruit fixe : ici des colonnes plus ou moins
   claires et un assombrissement vers les bords. L'écart-type temporel
   pixel par pixel (à droite) est, lui, presque uniforme.

Le bruit fixe se **corrige** : on mesure une fois pour toutes l'image
d'obscurité moyenne et la réponse de chaque pixel (*flat field*), puis on
les retire de chaque image. Le bruit temporel, lui, ne peut être réduit
qu'en moyennant. La norme EMVA 1288 sépare toujours les deux, et la
méthode est simple : la **différence de deux images** acquises dans les
mêmes conditions ne contient plus de bruit fixe,

.. math::

   \sigma_{y,\text{temp}}^2 = \tfrac12\,\mathrm{var}(y_A - y_B),

alors que la **moyenne d'un grand nombre d'images** ne contient presque
plus de bruit temporel.

Densité spectrale et bande passante
-----------------------------------

Pour un signal continu :math:`x(t)`, comme la tension en sortie d'un
amplificateur, la variance ne suffit plus : il faut savoir comment le bruit
se répartit en fréquence. On utilise la **densité spectrale de puissance**
unilatérale :math:`S_x(f)`, en V²/Hz, définie pour :math:`f \geq 0` et
telle que

.. math::

   \sigma_x^2 = \int_0^\infty S_x(f)\,|H(f)|^2\,\mathrm{d}f,

où :math:`H(f)` est la fonction de transfert du filtre (ou de
l'instrument) qui précède la mesure. Les fiches techniques donnent plutôt
la **densité spectrale d'amplitude** :math:`\sqrt{S_x}`, en
:math:`\text{V}/\sqrt{\text{Hz}}`.

Un bruit dont la densité est constante est dit **blanc**. Dans ce cas,

.. math::

   \sigma_x = \sqrt{S_x}\,\sqrt{\Delta f},
   \qquad \Delta f = \int_0^\infty |H(f)|^2\,\mathrm{d}f / |H(0)|^2,

où :math:`\Delta f` est la **bande passante équivalente de bruit**. Pour
un filtre du premier ordre de fréquence de coupure :math:`f_c`,
:math:`\Delta f = \tfrac{\pi}{2} f_c`. Pour une moyenne sur une durée
:math:`T`, :math:`\Delta f = 1/(2T)`. Réduire la bande passante réduit
donc le bruit blanc en :math:`\sqrt{\Delta f}` ; c'est le même résultat
que le moyennage, vu dans le domaine fréquentiel.

Le bruit de photons
-------------------

Le rayonnement lui-même est bruité. Les photons arrivent de façon
aléatoire et indépendante : le nombre détecté pendant un temps donné suit
une **loi de Poisson**,

.. math::

   P(n) = \frac{\mu^n}{n!}\,e^{-\mu}, \qquad \sigma^2 = \mu .

**La variance est égale à la moyenne.** C'est la propriété clé de tout ce
cours. Le rapport signal sur bruit d'une mesure limitée par le bruit de
photons vaut donc :math:`\mu/\sqrt\mu = \sqrt\mu` : il faut 10 000
photoélectrons pour atteindre un SNR de 100.

.. figure:: figures/bru_poisson.png
   :width: 100%
   :align: center

   Loi de Poisson (barres) et loi de Gauss de même moyenne et de même
   variance (trait), pour :math:`\mu = 2, 10, 100`. Au-delà de quelques
   dizaines, l'approximation gaussienne est excellente ; pour quelques
   photons, la loi est nettement asymétrique et ne prend que des valeurs
   entières.

Le processus de détection conserve la statistique de Poisson : si chaque
photon a une probabilité :math:`\eta` d'être converti en électron, le
nombre d'électrons suit encore une loi de Poisson, de moyenne
:math:`\mu_e = \eta\mu_p`. En revanche, une perte **après** détection
(un gain inférieur à un, un filtre numérique) ne la conserve pas.

Pour un courant :math:`I` mesuré dans une bande :math:`\Delta f`, la même
statistique donne le **bruit de grenaille** (*shot noise*) :

.. math::

   \sigma_I^2 = 2qI\,\Delta f .

Le bruit de quantification
--------------------------

Le convertisseur analogique-numérique arrondit la tension à l'entier le
plus proche. L'erreur commise est comprise entre :math:`-1/2` et
:math:`+1/2` DN. Si le signal varie sur plusieurs pas, cette erreur est
uniformément répartie, de variance

.. math::

   \sigma_q^2 = \int_{-1/2}^{1/2} x^2\,\mathrm{d}x = \frac{1}{12}\
   \text{DN}^2, \qquad \sigma_q \approx 0.29\ \text{DN}.

.. figure:: figures/bru_quantification.png
   :width: 95%
   :align: center

   Quantification d'un signal continu (à gauche) et erreur commise (à
   droite), en dents de scie entre :math:`-1/2` et :math:`+1/2` DN.

Ce terme est en général négligeable, sauf si le bruit total en entrée du
convertisseur est inférieur à environ 0.5 DN : la sortie devient alors
presque constante et **cache le bruit réel** (et toute variation fine du
signal). Un bon réglage de gain garantit que le bruit d'obscurité
représente au moins un pas de quantification.

Le modèle linéaire EMVA 1288
----------------------------

Tous ces ingrédients s'assemblent dans le modèle de la norme EMVA 1288,
qui décrit un pixel de caméra, mais aussi, à quelques adaptations près,
n'importe quel détecteur suivi d'une électronique d'acquisition.

.. figure:: figures/bru_modele.png
   :width: 100%
   :align: center

   Modèle linéaire d'un pixel. (1) :math:`\mu_p` photons arrivent pendant
   le temps de pose ; (2) une fraction :math:`\eta` est convertie en
   électrons ; (3) s'y ajoutent les électrons d'obscurité, de moyenne
   :math:`\mu_d` et de variance :math:`\sigma_d^2` ; (4) l'électronique
   convertit les électrons en DN avec le gain :math:`K` ; (5) le
   convertisseur ajoute le bruit de quantification ; (6) on lit
   :math:`\mu_y` et :math:`\sigma_y^2`.

En suivant la chaîne et en additionnant les variances indépendantes :

.. math::

   \mu_y = K\,(\mu_d + \eta\,\mu_p),
   \qquad
   \sigma_y^2 = K^2\,(\sigma_d^2 + \eta\,\mu_p) + \sigma_q^2 .

En remarquant que :math:`\eta\mu_p = (\mu_y - \mu_{y,d})/K`, où
:math:`\mu_{y,d} = K\mu_d` est le signal d'obscurité, on obtient la
relation fondamentale :

.. math::

   \boxed{\sigma_y^2 = \underbrace{K^2\sigma_d^2 + \sigma_q^2}_{\sigma_{y,d}^2}
   + K\,(\mu_y - \mu_{y,d})}

**La variance temporelle croît linéairement avec le signal, et la pente
est le gain de conversion** :math:`K`. Cette droite, appelée **courbe de
transfert photonique** (*photon transfer curve*, PTC), permet de mesurer
:math:`K` sans connaître ni le nombre de photons ni le rendement quantique.
Elle repose sur une seule hypothèse physique : la statistique de Poisson
des électrons. C'est la mesure centrale de la fiche
:doc:`/modes_operatoires/bruit_camera`.

Une fois :math:`K` connu, tout s'exprime en électrons : on divise les
signaux par :math:`K` et les variances par :math:`K^2`. Si de plus on
connaît :math:`\mu_p` (grâce à un éclairement mesuré), la pente de
:math:`\mu_y - \mu_{y,d}` en fonction de :math:`\mu_p` donne
:math:`K\eta`, donc le rendement quantique.

Rapport signal sur bruit
------------------------

Le signal utile est :math:`\mu_y - \mu_{y,d}`. Ramené en électrons, le
rapport signal sur bruit vaut

.. math::

   \text{SNR}(\mu_p) = \frac{\eta\,\mu_p}
   {\sqrt{\sigma_d^2 + \sigma_q^2/K^2 + \eta\,\mu_p}} .

Si l'on ne corrige pas le bruit fixe, il faut ajouter au dénominateur la
contribution de la PRNU, :math:`(\text{PRNU}\cdot\eta\mu_p)^2`, et celle de
la DSNU.

.. figure:: figures/bru_snr.png
   :width: 85%
   :align: center

   Rapport signal sur bruit en fonction du nombre de photons, en
   échelles logarithmiques. (A) Aux faibles flux, le bruit d'obscurité
   domine et le SNR croît comme :math:`\mu_p`. (B) Aux flux moyens, le
   bruit de photons domine : le SNR croît comme :math:`\sqrt{\eta\mu_p}`,
   parallèlement à la limite idéale :math:`\sqrt{\mu_p}`. (C) Aux forts
   flux, la PRNU non corrigée plafonne le SNR à :math:`1/\text{PRNU}`.
   La saturation arrête la courbe.

Trois grandeurs résument les performances :

- le **seuil de détection** :math:`\mu_{p,\min}`, nombre de photons pour
  lequel SNR = 1. En résolvant l'équation :

  .. math::

     \mu_{p,\min} = \frac{1}{\eta}\left(\frac12 +
     \sqrt{\frac14 + \sigma_d^2 + \frac{\sigma_q^2}{K^2}}\right)
     \approx \frac{\sigma_d}{\eta} \quad (\sigma_d \gg 1) ;

- la **capacité de saturation** :math:`\mu_{e,\text{sat}}`, nombre
  d'électrons au-delà duquel la réponse n'est plus linéaire (puits
  plein ou convertisseur saturé) ;
- la **dynamique** :math:`\text{DR} = \mu_{p,\text{sat}}/\mu_{p,\min}
  \approx \mu_{e,\text{sat}}/\sigma_d`, souvent exprimée en dB
  (:math:`20\log_{10}\text{DR}`).

Le SNR maximal, atteint juste avant la saturation, vaut
:math:`\sqrt{\mu_{e,\text{sat}}}` : un capteur de 10 000 e⁻ de capacité ne
peut pas dépasser un SNR de 100 sur une seule image, quel que soit le
reste de sa chaîne.

Exercices
---------

Exercice 1.1 · Addition quadratique
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Un pixel reçoit 400 photoélectrons. Son bruit de lecture vaut 3 e⁻, son
courant d'obscurité 50 e⁻/s et le temps de pose 2 s.

1. Calculer chacune des trois contributions au bruit, puis le bruit total.
2. Quel gain apporterait une caméra au bruit de lecture de 1 e⁻ ? Et une
   caméra refroidie au courant d'obscurité dix fois plus faible ?

.. solution::

   1. Bruit de photons :math:`\sqrt{400} = 20` e⁻ ; bruit du courant
      d'obscurité :math:`\sqrt{50 \times 2} = 10` e⁻ (c'est aussi un bruit
      de Poisson) ; lecture 3 e⁻. Total :
      :math:`\sqrt{400 + 100 + 9} = 22.6` e⁻, soit SNR = 17.7.
   2. Avec 1 e⁻ de lecture : :math:`\sqrt{501} = 22.4` e⁻, gain
      négligeable (1 %). Avec le refroidissement :
      :math:`\sqrt{400 + 10 + 9} = 20.5` e⁻, soit 10 % de mieux. Seul le
      bruit de photons est incompressible.

Exercice 1.2 · Combien d'images ?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

On souhaite mesurer la variance temporelle d'un pixel à 5 % près.

1. Combien d'images faut-il si l'on utilise un seul pixel ?
2. Avec la méthode de la différence de deux images sur une zone de
   :math:`500 \times 500` pixels uniformément éclairée, quelle précision
   obtient-on ?

.. solution::

   1. L'incertitude relative sur la variance vaut :math:`\sqrt{2/(N-1)}`.
      Pour 5 %, :math:`N - 1 = 2/0.05^2 = 800` images.
   2. La différence fournit :math:`250\,000` échantillons indépendants :
      :math:`\sqrt{2/250\,000} = 0.3\,\%`. C'est pourquoi la norme
      exploite la dimension spatiale pour estimer une grandeur temporelle,
      ce qui suppose que tous les pixels ont le même bruit (ce n'est pas le
      cas d'un sCMOS, voir le :doc:`02_cameras`).

Exercice 1.3 · Bande passante équivalente
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Un amplificateur présente un bruit blanc de :math:`20\
\text{nV}/\sqrt{\text{Hz}}` en sortie, suivi d'un filtre du premier
ordre coupant à 10 kHz.

1. Calculer le bruit rms en sortie du filtre.
2. Quelle serait la fréquence de coupure nécessaire pour descendre à
   :math:`1\ \mu\text{V}` rms ?

.. solution::

   1. :math:`\Delta f = \tfrac{\pi}{2} \times 10^4 = 15.7` kHz, donc
      :math:`\sigma = 20 \times 10^{-9} \times \sqrt{15\,700} = 2.5\
      \mu\text{V}`.
   2. Il faut :math:`\Delta f = (10^{-6}/(20\times10^{-9}))^2 = 2500` Hz,
      soit :math:`f_c = 2500 \times 2/\pi = 1.6` kHz.

Exercice 1.4 · Performances d'une caméra
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Une caméra a pour paramètres :math:`K = 0.42` DN/e⁻, :math:`\eta =
0.55`, :math:`\sigma_d = 7` e⁻ et :math:`\mu_{e,\text{sat}} = 3600` e⁻,
avec un convertisseur de 12 bits.

1. Calculer le seuil de détection en photons.
2. Calculer la dynamique, en rapport et en dB.
3. Calculer le SNR maximal. Combien d'images faut-il moyenner pour
   atteindre un SNR de 300 ?
4. Le bruit de quantification est-il négligeable ?

.. solution::

   1. :math:`\sigma_q/K = 0.29/0.42 = 0.69` e⁻, négligeable devant 7 e⁻.
      :math:`\mu_{p,\min} = (0.5 + \sqrt{0.25 + 49 + 0.48})/0.55 = 13.7`
      photons.
   2. :math:`\text{DR} = 3600/7 = 514`, soit 54 dB.
   3. :math:`\sqrt{3600} = 60`. Il faut :math:`(300/60)^2 = 25` images,
      chacune proche de la saturation.
   4. Oui : :math:`K\sigma_d = 2.9` DN, bien au-dessus d'un pas. On
      remarque que :math:`\mu_{e,\text{sat}} K = 1500` DN : la saturation
      est atteinte bien avant la fin de la plage du convertisseur
      (4095 DN), qui n'est donc utilisée qu'à 40 %.
