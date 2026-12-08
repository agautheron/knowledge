Chapitre 1 · Introduction : signaux, bruit et rappels de probabilités
=====================================================================

.. admonition:: Objectifs
   :class: objectives

   - Classer un signal selon sa morphologie, son énergie et sa nature
     (déterministe ou aléatoire).
   - Énoncer l'origine physique des principales sources de bruit.
   - Manipuler les outils de probabilités continues utiles au cours :
     densité de probabilité, fonction de répartition, espérance, moments.

Diapositives du cours : `diapositives <../slides/introduction/index.html>`__.

Qu'est-ce qu'un signal ?
------------------------

.. admonition:: Définition

   Un signal est l'**évolution d'une mesure physique** observée en sortie
   d'un système ; il modélise une information à transmettre.

Un signal peut être **temporel** (une tension enregistrée par un
microphone, par exemple) ou **spatial** (une image, une carte de
température).

Classification morphologique
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

On distingue les signaux selon que le temps et l'amplitude sont continus ou
discrets :

.. figure:: ../figures/sa_morphologie.png
   :width: 85%

   Classification morphologique. Le passage du temps continu au temps
   discret est l'échantillonnage ; le passage de l'amplitude continue à
   l'amplitude discrète est la quantification.

- **temps continu, amplitude continue** : signal analogique :math:`x(t)` ;
- **temps discret, amplitude continue** : signal échantillonné
  :math:`x[k]` ;
- **temps continu, amplitude discrète** : signal quantifié
  :math:`x_q(t)` ;
- **temps discret, amplitude discrète** : signal numérique
  :math:`x_q[k]`.

Classification énergétique
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 20 40 40

   * -
     - Énergie
     - Puissance moyenne
   * - Temps continu
     - :math:`E_x = \displaystyle\int_{\mathbb{R}} |x(t)|^2\,\mathrm{d}t`
     - :math:`\bar{P}_x = \displaystyle\lim_{D\to\infty}\frac{1}{2D}\int_{-D}^{D}|x(t)|^2\,\mathrm{d}t`
   * - Temps discret
     - :math:`E_x = \displaystyle\sum_{k} |x[k]|^2`
     - :math:`\bar{P}_x = \displaystyle\lim_{K\to\infty}\frac{1}{2K+1}\sum_{k=-K}^{K}|x[k]|^2`

On en déduit trois familles :

- les signaux à **énergie finie**, donc à puissance moyenne nulle : signaux
  physiquement mesurés ou transitoires ;
- les signaux à énergie infinie et **puissance moyenne finie** : constante,
  échelon, signaux périodiques… ;
- les signaux à énergie infinie et puissance moyenne infinie : signaux
  divergents.

Les outils d'analyse diffèrent selon la famille :

.. list-table::
   :header-rows: 1
   :widths: 24 38 38

   * -
     - Énergie finie
     - Puissance moyenne finie
   * - Autocorrélation (temps continu)
     - :math:`\gamma_x(\tau) = \displaystyle\int_{\mathbb{R}} x(t)\,x^*(t-\tau)\,\mathrm{d}t`
     - :math:`\gamma_x(\tau) = \displaystyle\lim_{D\to\infty}\frac{1}{2D}\int_{-D}^{D} x(t)\,x^*(t-\tau)\,\mathrm{d}t`
   * - Autocorrélation (temps discret)
     - :math:`\gamma_x[n] = \displaystyle\sum_{k} x[k]\,x^*[k-n]`
     - :math:`\gamma_x[n] = \displaystyle\lim_{K\to\infty}\frac{1}{2K+1}\sum_{k=-K}^{K} x[k]\,x^*[k-n]`
   * - Valeur à l'origine
     - :math:`\gamma_x(0) = E_x`
     - :math:`\gamma_x(0) = \bar{P}_x`
   * - Densité spectrale
     - densité spectrale d'énergie (DSE) :math:`\Gamma_x(\nu) = |X(\nu)|^2`
     - densité spectrale de puissance (DSP) :math:`\Gamma_x(\nu) = \mathrm{TF}\left(\gamma_x(\tau)\right)`
   * - Intercorrélation (temps continu)
     - :math:`\gamma_{xy}(\tau) = \displaystyle\int_{\mathbb{R}} x(t)\,y^*(t-\tau)\,\mathrm{d}t`
     - :math:`\gamma_{xy}(\tau) = \displaystyle\lim_{D\to\infty}\frac{1}{2D}\int_{-D}^{D} x(t)\,y^*(t-\tau)\,\mathrm{d}t`
   * - Densité spectrale d'interaction
     - DSE :math:`\Gamma_{xy}(\nu) = X(\nu)\,Y^*(\nu)`
     - DSP :math:`\Gamma_{xy}(\nu) = \mathrm{TF}\left(\gamma_{xy}(\tau)\right)`

Pour un signal à puissance moyenne finie, la transformée de Fourier n'existe
qu'au sens des distributions.

.. admonition:: Exercice 1.1

   Calculer la fonction d'autocorrélation et l'énergie du signal

   .. math::

      x(t) = A\sin(2\pi\nu_0 t)\,\Pi_T(t) \qquad \text{avec } \nu_0 T \gg 1,

   où :math:`\Pi_T` est la fonction porte de largeur :math:`T` centrée en 0.

.. admonition:: Exercice 1.2

   Calculer la fonction d'autocorrélation et la puissance moyenne du signal
   :math:`x(t) = A\sin(2\pi\nu_0 t)`.

Classification phénoménologique
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Les signaux sont enfin classés selon leur nature :

- **déterministes** : périodiques, ou non périodiques (quasi-périodiques,
  transitoires) ;
- **aléatoires** : stationnaires (ergodiques ou non) ou non stationnaires.

Ces notions de stationnarité et d'ergodicité sont définies au
:doc:`02_caracterisation`.

Du signal déterministe au signal aléatoire
------------------------------------------

Considérons le signal :math:`s(t) = \sin(2\pi\nu_0 t)` avec
:math:`\nu_0 = 5` Hz, enregistré pendant 1 s et échantillonné à
:math:`\nu_e = 100` Hz. Pour chaque situation ci-dessous, caractérisez le
signal : nature (discret ou continu), durée, nombre de points, fréquence
d'échantillonnage, caractère déterministe, signal utile, énergie, puissance
moyenne, densité spectrale et bande spectrale.

1. **Signal déterministe.** Un enregistrement unique de :math:`s(t)`.
2. **Signal certain à paramètre aléatoire.** On rallume l'oscilloscope et on
   refait plusieurs enregistrements : la **phase** à l'origine change d'un
   enregistrement à l'autre. Si l'amplificateur est défaillant, c'est
   l'**amplitude** qui change.
3. **Signal aléatoire.** Si le capteur est défectueux, chaque
   enregistrement est différent et imprévisible. En superposant de
   nombreux enregistrements, on voit cependant apparaître des
   **caractéristiques communes** : une valeur moyenne et une dispersion
   autour de celle-ci, qui évoluent avec le temps.

.. figure:: ../figures/sa_realisations.png
   :width: 85%

   Trente réalisations d'un signal aléatoire (sinusoïde bruitée). En noir,
   la moyenne statistique ; en tirets, la moyenne plus ou moins un
   écart type.

.. list-table::
   :header-rows: 1

   * - Signal déterministe
     - Signal aléatoire
   * - amplitude connue à tout instant
     - imprévisible (**processus aléatoire**)
   * - prévisible
     - une expérience donne une réalisation possible
   * - reproductible
     - observations différentes, mais **caractéristiques communes**

Objectifs du module
~~~~~~~~~~~~~~~~~~~

Le traitement des signaux aléatoires modélise et analyse les **phénomènes
aléatoires**, en particulier le **bruit** : leurs amplitudes sont
imprévisibles, mais ils présentent des **caractéristiques statistiques
communes** d'une observation à l'autre. Le module vise à :

1. énoncer l'origine physique des sources de bruit (chapitre 1) ;
2. définir les grandeurs qui permettent de **caractériser** un signal
   aléatoire (chapitre 2) ;
3. **estimer** ces caractéristiques lorsqu'elles sont inconnues
   (chapitre 3) ;
4. **filtrer** les signaux aléatoires (chapitre 4).

Origines physiques du bruit
---------------------------

Le bruit peut être d'origine **externe**, agissant sur le phénomène
observé :

- parasites « naturels » : perturbations atmosphériques, parasites solaires
  et cosmiques, bruit thermodynamique… ;
- parasites « artificiels » : décharges électriques de haute tension,
  moteurs électriques, systèmes d'allumage des moteurs à explosion,
  communications radiofréquences, tubes fluorescents d'éclairage…

Il peut aussi être d'origine **interne**, lié à l'appareil de mesure ou de
génération du signal :

.. list-table::
   :header-rows: 1

   * - Bruit
     - Origine typique
   * - Thermique
     - résistances
   * - De grenaille
     - jonctions, optique
   * - De scintillation
     - défauts dans le matériau semi-conducteur
   * - De quantification
     - conversion analogique-numérique
   * - Impulsionnel
     - disque vinyle, erreur de transmission

Bruit thermique
~~~~~~~~~~~~~~~

Le bruit thermique, ou bruit de **Johnson-Nyquist**, est produit par
l'agitation thermique des électrons dans un conducteur : la chaleur agite
les électrons, qui ont parfois assez d'énergie pour être comptés comme un
signal.

- J. B. Johnson (Bell Labs) l'a mesuré en 1926-1928 : la tension de bruit
  quadratique moyenne est **proportionnelle à la résistance**
  :math:`R`, indépendamment de la nature de la résistance, et la puissance
  de bruit est **proportionnelle à la température** :math:`T`.
- H. Nyquist (Bell Labs) l'a interprété en 1928. Dans une bande de
  fréquence :math:`\mathrm{d}\nu`, la tension de bruit vérifie

  .. math::

     \overline{e^2}\,\mathrm{d}\nu = 4 R k_B T\,\mathrm{d}\nu,

  où :math:`k_B` est la constante de Boltzmann.

Dans un capteur d'image, ce phénomène crée un niveau moyen qui s'accumule
avec le temps de pose, d'autant plus vite que la température est élevée,
et une fluctuation aléatoire autour de ce niveau : c'est le bruit temporel
thermique. **Correction** : on réduit le bruit en refroidissant le capteur,
et on retire le signal thermique moyen à l'aide d'images prises dans le
noir (*darks*).

Bruit de grenaille
~~~~~~~~~~~~~~~~~~

Le bruit de grenaille (bruit de **Schottky**, bruit quantique, *shot noise*)
se modélise par un processus de Poisson. En électronique, il vient de ce
que le courant n'est pas continu mais formé de porteurs de charge
élémentaires : le bruit est dû à la fluctuation dans le temps du flux de
porteurs qui traversent une jonction (:math:`I = \mathrm{d}Q/\mathrm{d}t`).
Il existe aussi en optique, pour un flux lumineux formé de photons.

Ce bruit est proportionnel à la **racine carrée** du signal reçu : quand le
signal est multiplié par 4, le bruit est multiplié par 2. Le rapport signal
sur bruit d'une image posée 60 s est ainsi deux fois meilleur que celui
d'une pose de 15 s. Il est d'autant plus visible que le flux est faible et
que l'image doit être amplifiée. **Correction** : augmenter le temps de pose
unitaire et empiler les images.

Bruits non fondamentaux
~~~~~~~~~~~~~~~~~~~~~~~

D'autres bruits, dont l'interprétation prête parfois à controverse, existent :
bruit de scintillation, bruit en créneaux et bruit d'avalanche (ces deux
derniers ne sont pas traités dans ce cours).

**Bruit de scintillation** (bruit de scintillement, de papillotement, de
basse fréquence ou *flicker noise*). Il est toujours présent dans les
composants actifs et dans certains composants passifs. Il est surtout causé
par des impuretés ou des défauts du semi-conducteur, qui capturent ou
libèrent des électrons au hasard. Les semi-conducteurs de petite surface
(par exemple les très petits pixels) y sont plus sensibles. Il est lié au
passage d'un courant : sans courant, pas de bruit de scintillation.
**Correction** : intégrer un grand nombre de poses et, dans une moindre
mesure, soustraire des *darks*.

**Bruit de quantification.** Il apparaît lors de la conversion
analogique-numérique. L'amplitude du signal, continue, est convertie en une
valeur codée sur un nombre fini de niveaux : c'est un arrondi, comme payer
ses courses avec des pièces de 1 € alors que les prix sont donnés en
centimes. Il se traduit par des dégradés en escalier et du grain dans les
images. **Correction** : adapter le gain pour exploiter toute la dynamique,
empiler les poses pour moyenner les erreurs d'arrondi ; le *dithering*
réduit aussi ses effets.

Rappels de probabilités continues
---------------------------------

Variable aléatoire continue
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Définition

   Une **variable aléatoire** (VA) est une expérience dont le résultat n'est
   pas prévisible, mais dont l'ensemble des résultats possibles est connu.
   Une variable aléatoire **continue** peut prendre une infinité non
   dénombrable de valeurs.

Exemple : la taille d'un enfant à un âge donné. La loi d'une VA discrète
(un dé, par exemple) se représente par un histogramme
:math:`P(X = x_i)`. Pour une VA continue, l'histogramme devient infiniment
fin : la probabilité d'une valeur précise est nulle, et on utilise une
densité.

Densité de probabilité et fonction de répartition
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Densité de probabilité (DDP)

   La densité de probabilité :math:`f_X` d'une VA continue :math:`X`
   vérifie :

   - :math:`f_X(x) \geq 0` pour tout :math:`x \in \mathbb{R}` ;
   - :math:`f_X` est continue, sauf éventuellement en un nombre fini de
     points ;
   - :math:`\displaystyle\int_{-\infty}^{+\infty} f_X(x)\,\mathrm{d}x = 1`.

   Dans la notation :math:`f_X(x)`, l'indice :math:`X` désigne la VA et
   :math:`x` la variable qui parcourt les valeurs possibles.

.. admonition:: Fonction de répartition

   La fonction de répartition de :math:`X` est
   :math:`F_X(x) = P(X \leq x) = \displaystyle\int_{-\infty}^{x} f_X(u)\,\mathrm{d}u` :
   c'est une primitive de :math:`f_X`. Elle est **croissante**, avec
   :math:`F_X(-\infty) = 0`, :math:`F_X(+\infty) = 1`, et

   .. math::

      P(a \leq X \leq b) = \int_a^b f_X(x)\,\mathrm{d}x = F_X(b) - F_X(a).

Variables indépendantes et loi conjointe
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Deux VA continues :math:`X` et :math:`Y` sont **indépendantes** si, pour tout
couple :math:`(a, b)`,
:math:`P\left((X \leq a) \cap (Y \leq b)\right) = P(X \leq a)\,P(Y \leq b)`.

La **densité conjointe** :math:`f_{X,Y}(x, y)` d'un couple de VA est positive
et d'intégrale 1 sur :math:`\mathbb{R}^2`. La fonction de répartition
conjointe est

.. math::

   F_{X,Y}(a, b) = P\left((X \leq a) \cap (Y \leq b)\right)
   = \int_{-\infty}^{a}\int_{-\infty}^{b} f_{X,Y}(x, y)\,\mathrm{d}x\,\mathrm{d}y .

Si :math:`X` et :math:`Y` sont indépendantes,
:math:`F_{X,Y}(x, y) = F_X(x)\,F_Y(y)`.

Changement de variable
~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Théorème de transfert

   Soient :math:`X` une VA et :math:`g` une fonction dérivable. On pose
   :math:`Y = g(X)`. Alors

   .. math::

      f_Y(y) = \sum_{i=1}^{N} \frac{f_X(x_i)}{|g'(x_i)|},

   où les :math:`x_i` sont les :math:`N` solutions de l'équation
   :math:`y = g(x)`.

Caractéristiques statistiques
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

L'**espérance** (moyenne statistique) d'une VA continue est, sous réserve de
convergence,

.. math::

   \mathbb{E}(X) = \int_{-\infty}^{+\infty} x\,f_X(x)\,\mathrm{d}x .

Elle **localise** la distribution. Pour deux réels :math:`a, b` et deux VA
:math:`X, Y` :

- linéarité : :math:`\mathbb{E}(aX + bY) = a\,\mathbb{E}(X) + b\,\mathbb{E}(Y)` ;
- produit : si :math:`X` et :math:`Y` sont indépendantes,
  :math:`\mathbb{E}(XY) = \mathbb{E}(X)\,\mathbb{E}(Y)` ;
- transfert : pour :math:`Z = g(X)`,
  :math:`\mathbb{E}(Z) = \displaystyle\int_{-\infty}^{+\infty} g(x)\,f_X(x)\,\mathrm{d}x`.

La **variance** est l'espérance du carré de la variable centrée :

.. math::

   V(X) = \mathbb{E}\left((X - \mathbb{E}(X))^2\right)
        = \mathbb{E}(X^2) - \mathbb{E}(X)^2
   \quad\text{(formule de Koenig-Huygens)}.

Elle décrit l'**étalement** de la distribution, et
:math:`V(aX + b) = a^2\,V(X)`. L'**écart type**
:math:`\sigma = \sqrt{V(X)}` a la dimension de :math:`X`, et
:math:`\sigma(aX + b) = |a|\,\sigma(X)`.

Une VA :math:`Y` est **centrée réduite** si :math:`\mathbb{E}(Y) = 0` et
:math:`V(Y) = 1`. Si :math:`\mathbb{E}(X) = \mu` et :math:`V(X) = \sigma^2`,
la variable :math:`Y = (X - \mu)/\sigma` est centrée réduite, et
:math:`X = \sigma Y + \mu`. Cette opération ne modifie pas l'allure de la
densité.

Moments statistiques
~~~~~~~~~~~~~~~~~~~~

Les moments décrivent la **forme** de la distribution :

- moment ordinaire d'ordre :math:`n` :
  :math:`m_n = \mathbb{E}(X^n) = \displaystyle\int_{\mathbb{R}} x^n f_X(x)\,\mathrm{d}x` ;
  la moyenne (ordre 1) localise la distribution ;
- moment centré d'ordre :math:`n \geq 2` :
  :math:`\tilde{m}_n = \mathbb{E}\left((X - \mu)^n\right)`, avec
  :math:`\mu = m_1` ; la variance (ordre 2) décrit l'étalement ;
- moment centré réduit d'ordre :math:`n \geq 3` :
  :math:`\hat{m}_n = \mathbb{E}\left(\left(\frac{X - \mu}{\sigma}\right)^n\right)`,
  avec :math:`\sigma = \sqrt{\tilde{m}_2}`. L'ordre 3 décrit l'**asymétrie**
  autour de la moyenne, l'ordre 4 (**kurtosis**) l'**aplatissement**
  relativement à la variance.

Lois usuelles continues
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1

   * - Loi
     - DDP :math:`f_X(x)`
     - Espérance
     - Variance
   * - Uniforme :math:`\mathcal{U}(a, b)`
     - :math:`\frac{1}{b-a}\,\mathbb{1}_{[a,b]}(x)`
     - :math:`\frac{a+b}{2}`
     - :math:`\frac{(b-a)^2}{12}`
   * - Normale :math:`\mathcal{N}(\mu, \sigma)`
     - :math:`\frac{1}{\sigma\sqrt{2\pi}}\exp\left(-\frac{(x-\mu)^2}{2\sigma^2}\right)`
     - :math:`\mu`
     - :math:`\sigma^2`
   * - Exponentielle :math:`\mathcal{E}(\lambda)`
     - :math:`\lambda e^{-\lambda x}\,\mathbb{1}_{\mathbb{R}^+}(x)`
     - :math:`\frac{1}{\lambda}`
     - :math:`\frac{1}{\lambda^2}`

Un processus :math:`X` est dit **gaussien** si ses amplitudes suivent une loi
normale :math:`\mathcal{N}(\mu, \sigma)`. Environ 99,7 % des valeurs sont
comprises entre :math:`\mu - 3\sigma` et :math:`\mu + 3\sigma`, et le
kurtosis d'une VA gaussienne vaut 3.

.. figure:: ../figures/sa_gaussienne.png
   :width: 60%

   Densité de la loi normale : 99,7 % des valeurs sont dans l'intervalle
   :math:`[\mu - 3\sigma, \mu + 3\sigma]`.

.. admonition:: Théorème central limite

   Soient :math:`X_1, \dots, X_N` des VA **indépendantes et identiquement
   distribuées**, d'espérance :math:`\mu` et d'écart type :math:`\sigma`.
   Pour :math:`N` assez grand, :math:`S_N = \sum_{n=1}^N X_n` et
   :math:`M_N = S_N/N` suivent approximativement des lois normales :

   .. math::

      S_N \sim \mathcal{N}\left(N\mu, \sigma\sqrt{N}\right), \qquad
      M_N \sim \mathcal{N}\left(\mu, \frac{\sigma}{\sqrt{N}}\right).

   Il justifie l'emploi de la loi normale pour modéliser des phénomènes
   qui résultent de la superposition de très nombreux phénomènes
   individuels indépendants, comme le bruit.

.. admonition:: À retenir

   Un signal aléatoire a des amplitudes **imprévisibles**, mais ses
   réalisations partagent des **caractéristiques statistiques communes**.
   La suite du module définit ces caractéristiques (chapitre 2), apprend à
   les estimer (chapitre 3) et à filtrer ces signaux (chapitre 4).
