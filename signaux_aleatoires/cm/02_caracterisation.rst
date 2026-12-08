Chapitre 2 · Caractérisation des signaux aléatoires
===================================================

.. admonition:: Objectifs
   :class: objectives

   - Décrire un signal aléatoire par ses moments statistiques : moyenne,
     puissance moyenne, autocorrélation.
   - Vérifier la stationnarité et l'ergodicité d'un processus.
   - Relier autocorrélation et densité spectrale de puissance (théorème de
     Wiener-Khintchine).
   - Caractériser un bruit (blanc, coloré) et mesurer la qualité d'un signal
     bruité par son rapport signal à bruit.
   - Prédire les caractéristiques d'un signal aléatoire en sortie d'un
     filtre linéaire invariant dans le temps.

Diapositives du cours : `diapositives <../slides/caracterisation/index.html>`__.

Signal aléatoire et moments statistiques
----------------------------------------

.. admonition:: Signal aléatoire

   Un signal aléatoire :math:`X(t) = X(t, \varepsilon)` est un **processus
   aléatoire dépendant du temps** :

   - à :math:`\varepsilon_k` fixé, l'**observation**
     :math:`x_k(t) = X(t, \varepsilon_k)` est une réalisation, c'est-à-dire
     un signal déterministe ;
   - à :math:`t_0` fixé, l'**amplitude** :math:`X(t_0) = X(t_0, \varepsilon)`
     est une variable aléatoire.

.. figure:: ../figures/sa_realisations.png
   :width: 85%

   Plusieurs réalisations d'un même signal aléatoire. À un instant
   :math:`t_0` fixé, les valeurs prises par les réalisations forment
   l'échantillon d'une variable aléatoire, dont l'histogramme normalisé
   approche la DDP.

En pratique, la DDP de :math:`X(t_0)` est estimée par l'**histogramme
normalisé** des valeurs prises à :math:`t_0` par un grand nombre de
réalisations.

Moyenne statistique
~~~~~~~~~~~~~~~~~~~

.. admonition:: Moyenne statistique

   .. math::

      m_X(t_0) = \mathbb{E}\big(X(t_0)\big)
      = \int_{\mathbb{R}} x\, f_{X(t_0)}(x)\,\mathrm{d}x.

Le signal **centré** associé à :math:`X` est
:math:`\tilde{X}(t) = X(t) - m_X(t)`.

Puissance moyenne statistique et variance
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Puissance moyenne statistique

   .. math::

      \bar{P}_X(t_0) = \mathbb{E}\big(|X(t_0)|^2\big).

La variance mesure la dispersion autour de la moyenne :

.. math::

   \sigma_X^2(t_0) = \mathbb{E}\big(|X(t_0) - m_X(t_0)|^2\big)
   = \bar{P}_X(t_0) - |m_X(t_0)|^2.

Autocorrélation et intercorrélation statistiques
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Autocorrélation statistique

   .. math::

      \gamma_X(t_1, t_2) = \mathbb{E}\big(X(t_1)\, X^*(t_2)\big).

   Elle mesure la ressemblance du signal avec lui-même entre deux instants.
   En particulier, :math:`\bar{P}_X(t_0) = \gamma_X(t_0, t_0)`.

.. admonition:: Intercorrélation statistique

   Pour deux signaux aléatoires :math:`X` et :math:`Y` :

   .. math::

      \gamma_{XY}(t_1, t_2) = \mathbb{E}\big(X(t_1)\, Y^*(t_2)\big).

   Attention : en général, :math:`\gamma_{XY} \neq \gamma_{YX}`.

Exemples
~~~~~~~~

On étudie quatre signaux de la forme
:math:`X(t) = A \sin(2\pi\nu_0 t + \Phi)`, dans lesquels l'aléa porte sur un
paramètre différent.

.. admonition:: Exemple 1 · Sinus à amplitude aléatoire

   On pose :math:`X(t) = A \sin(2\pi\nu_0 t + \varphi_0)` avec
   :math:`A \sim \mathcal{U}([0, B])` et :math:`\varphi_0` fixé. À
   :math:`t_0` fixé, on note :math:`s_0 = \sin(2\pi\nu_0 t_0 + \varphi_0)`.

   - :math:`X(t_0) = s_0 A` suit une loi uniforme de densité
     :math:`1/(B|s_0|)` sur un intervalle de longueur :math:`B|s_0|` ;
   - :math:`m_X(t_0) = \dfrac{B}{2}\, s_0` et
     :math:`\bar{P}_X(t_0) = \dfrac{B^2}{3}\, s_0^2`.

   La moyenne et la puissance dépendent de :math:`t_0` : le signal n'est
   pas stationnaire.

.. admonition:: Exemple 2 · Sinus bruité

   On pose :math:`X(t) = A \sin(2\pi\nu_0 t) + B(t)`, où :math:`B(t)` est
   un bruit centré. La moyenne :math:`m_X(t_0) = A\sin(2\pi\nu_0 t_0)`
   dépend de l'instant : le signal n'est pas stationnaire.

.. admonition:: Exemple 3 · Phase aléatoire et amplitude croissante

   Quand la phase est aléatoire mais que l'amplitude croît avec le temps, la
   moyenne reste constante tandis que la puissance moyenne augmente : le
   signal est stationnaire à l'ordre 1, mais pas à l'ordre 2.

.. admonition:: Exemple 4 · Sinus à phase aléatoire

   On pose :math:`X(t) = A \sin(2\pi\nu_0 t + \Phi)` avec
   :math:`\Phi \sim \mathcal{U}([0, 2\pi[)`. À :math:`t_0` fixé,
   :math:`X(t_0) = A \sin(\Phi + p_0) \in [-A, A]` avec
   :math:`p_0 = 2\pi\nu_0 t_0`.

   - Fonction de répartition :
     :math:`F_{X(t_0)}(x) = \dfrac{1}{2} + \dfrac{1}{\pi}\arcsin\dfrac{x}{A}`
     pour :math:`x \in [-A, A]` ;
   - DDP :
     :math:`f_{X(t_0)}(x) = \dfrac{1}{\pi\sqrt{A^2 - x^2}}` sur
     :math:`]-A, A[` ;
   - moyenne :math:`m_X(t_0) = 0` ;
   - puissance moyenne : en utilisant
     :math:`\sin^2 x = \tfrac{1}{2}(1 - \cos 2x)`,

     .. math::

        \mathbb{E}\big(X(t_0)^2\big)
        = \frac{A^2}{2\pi}\int_0^{2\pi}\frac{1 - \cos\big(2(\varphi + p_0)\big)}{2}\,\mathrm{d}\varphi
        = \frac{A^2}{2}.

   Moyenne et puissance ne dépendent pas de :math:`t_0` : ce signal est
   stationnaire à l'ordre 2. Il est aussi ergodique : sa moyenne
   temporelle (nulle) et sa puissance temporelle (:math:`A^2/2`) coïncident
   avec les moments statistiques.

.. figure:: ../figures/sa_phase_aleatoire.png
   :width: 85%

   Réalisations d'un sinus à phase aléatoire. La moyenne statistique
   (en noir) est nulle à chaque instant.

Stationnarité et ergodicité
---------------------------

.. admonition:: Stationnarité au sens strict

   Un signal aléatoire est stationnaire au sens strict si **toutes** ses
   propriétés statistiques sont invariantes par translation dans le temps.

Cette définition est difficile à vérifier en pratique. On utilise des
notions plus faibles :

.. admonition:: Stationnarité au sens large

   - **à l'ordre 1** : la moyenne :math:`m_X(t) = m_X` ne dépend pas du
     temps ;
   - **à l'ordre 2** : le signal est stationnaire à l'ordre 1 et son
     autocorrélation ne dépend que du retard :math:`\tau = t_1 - t_2` :

     .. math::

        \gamma_X(t_1, t_2) = \gamma_X(t_1 - t_2) = \gamma_X(\tau).

     La puissance moyenne :math:`\bar{P}_X = \gamma_X(0)` est alors
     constante.

.. admonition:: Ergodicité

   Un signal aléatoire stationnaire est ergodique si ses **moments
   temporels**, calculés sur une seule réalisation, sont égaux à ses
   **moments statistiques**, calculés sur l'ensemble des réalisations
   (théorème de Birkhoff). Par exemple :

   .. math::

      \lim_{D\to\infty}\frac{1}{2D}\int_{-D}^{D} x_k(t)\,\mathrm{d}t
      = \mathbb{E}\big(X(t)\big).

L'ergodicité justifie l'estimation des moments à partir d'**une seule**
réalisation, qui est souvent tout ce dont on dispose. Dans la pratique, on la
suppose le plus souvent.

Signaux stationnaires à l'ordre 2
---------------------------------

Pour un signal stationnaire à l'ordre 2 de puissance moyenne finie,
l'autocorrélation s'écrit :

.. math::

   \gamma_X(\tau) = \mathbb{E}\big(X(t)\, X^*(t - \tau)\big).

Propriétés de l'autocorrélation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Rayon de corrélation

   Le **rayon de corrélation** :math:`\tau_c` est le premier zéro de
   :math:`\gamma_{\tilde{X}}`, ou de son enveloppe. Au-delà d'un retard
   :math:`\tau > \tau_c`, on peut considérer que :math:`\tilde{X}(t)` et
   :math:`\tilde{X}(t - \tau)` ne sont pas corrélés.

.. admonition:: Maximum en zéro

   L'autocorrélation est maximale en zéro :

   .. math::

      |\gamma_X(\tau)| \le \gamma_X(0) = \bar{P}_X = \sigma_X^2 + m_X^2.

   De même, :math:`|\gamma_{XY}(\tau)| \le \sqrt{\gamma_X(0)\,\gamma_Y(0)}`.

.. admonition:: Symétrie

   .. list-table::
      :header-rows: 1

      * -
        - :math:`X(t)` réel
        - :math:`X(t)` complexe
      * - Autocorrélation
        - :math:`\gamma_X(\tau) = \gamma_X(-\tau)`
        - :math:`\gamma_X(\tau) = \gamma_X^*(-\tau)`
      * - Intercorrélation
        - :math:`\gamma_{XY}(\tau) = \gamma_{YX}(-\tau)`
        - :math:`\gamma_{XY}(\tau) = \gamma_{YX}^*(-\tau)`

.. admonition:: Décorrélation

   Deux signaux sont **décorrélés** si
   :math:`\mathbb{E}\big(\tilde{X}(t)\,\tilde{Y}^*(t)\big) = 0`.
   L'indépendance implique la décorrélation. La réciproque est fausse en
   général.

.. admonition:: Exercice 2.1

   Montrer que l'autocorrélation du sinus à phase aléatoire de l'exemple 4
   vaut :math:`\gamma_X(\tau) = \dfrac{A^2}{2}\cos(2\pi\nu_0\tau)`.

Densité spectrale de puissance
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Une réalisation :math:`x_k(t)` est un signal déterministe : on sait
calculer sa transformée de Fourier, donc sa densité spectrale. En revanche,
:math:`X(t_0)` est une variable aléatoire, dont la TF n'a pas de sens
direct. L'autocorrélation :math:`\gamma_X(\tau)`, elle, est une fonction
**déterministe** du retard : on peut en prendre la TF.

.. admonition:: Théorème de Wiener-Khintchine

   La **densité spectrale de puissance moyenne** (DSP) d'un signal
   aléatoire stationnaire à l'ordre 2 est la transformée de Fourier de son
   autocorrélation statistique :

   .. math::

      \Gamma_X(\nu) = \mathrm{TF}\big(\gamma_X(\tau)\big)
      = \int_{\mathbb{R}} \gamma_X(\tau)\, e^{-2i\pi\nu\tau}\,\mathrm{d}\tau,
      \qquad
      \gamma_X(\tau) = \int_{\mathbb{R}} \Gamma_X(\nu)\, e^{2i\pi\nu\tau}\,\mathrm{d}\nu.

Cette définition est identique à celle de la DSP d'un signal déterministe de
puissance finie. Ses propriétés :

- :math:`\Gamma_X(\nu)` est réelle et positive ; elle est paire si
  :math:`X` est réel ;
- la puissance moyenne est l'intégrale de la DSP :
  :math:`\bar{P}_X = \gamma_X(0) = \displaystyle\int_{\mathbb{R}}\Gamma_X(\nu)\,\mathrm{d}\nu` ;
- la puissance contenue dans la bande :math:`[\nu_1, \nu_2]` vaut
  :math:`\displaystyle\int_{\nu_1}^{\nu_2}\Gamma_X(\nu)\,\mathrm{d}\nu`.

De même, l'**interspectre** est la TF de l'intercorrélation :
:math:`\Gamma_{XY}(\nu) = \mathrm{TF}\big(\gamma_{XY}(\tau)\big)`.

.. admonition:: Exemple · DSP du sinus à phase aléatoire

   À partir du résultat de l'exercice 2.1 :

   .. math::

      \Gamma_X(\nu) = \frac{A^2}{4}\big(\delta(\nu - \nu_0) + \delta(\nu + \nu_0)\big),
      \qquad
      \bar{P}_X = \int_{\mathbb{R}}\Gamma_X(\nu)\,\mathrm{d}\nu = \frac{A^2}{2}.

Synthèse : carte d'identité d'un signal aléatoire
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pour un signal aléatoire stationnaire (et ergodique) :

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Grandeur
     - Expression
   * - Moyenne
     - :math:`m_X = \mathbb{E}\big(X(t)\big)`
   * - Puissance moyenne
     - :math:`\bar{P}_X = \mathbb{E}\big(|X(t)|^2\big) = \gamma_X(0) = \displaystyle\int_{\mathbb{R}}\Gamma_X(\nu)\,\mathrm{d}\nu`
   * - Autocorrélation
     - :math:`\gamma_X(\tau) = \mathbb{E}\big(X(t)\,X^*(t - \tau)\big)`
   * - DSP
     - :math:`\Gamma_X(\nu) = \mathrm{TF}\big(\gamma_X(\tau)\big)` (Wiener-Khintchine)

On complète ainsi la « carte d'identité » d'un signal déterministe (nature,
énergie, puissance, densité spectrale) par une partie aléatoire : variable
aléatoire, DDP, moyenne et puissance statistiques, stationnarité (et à quel
ordre), ergodicité, DSP. Pour un bruit pur, seule la partie aléatoire a un
sens.

Notions de bruit
----------------

Un **bruit** est un signal aléatoire, en général non désiré, qui se
superpose au signal utile. On considère le plus souvent un bruit
**additif** : le signal observé est :math:`X(t) = s(t) + B(t)`.

La modélisation du bruit sert notamment à :

- concevoir un **filtrage optimal** qui atténue le bruit ;
- **détecter** la présence d'un signal connu noyé dans le bruit ;
- **prédire** l'évolution d'un signal (filtrage prédictif).

Bruit blanc
~~~~~~~~~~~

Par analogie avec la lumière blanche, qui contient toutes les longueurs
d'onde du visible en proportions équivalentes, un bruit blanc contient
**toutes les fréquences** en proportions équivalentes.

.. admonition:: Bruit blanc

   Un bruit blanc :math:`B(t)` est un processus aléatoire dont la DSP est
   constante :

   .. math::

      \Gamma_B(\nu) = \Gamma_0,
      \qquad
      \gamma_B(\tau) = \Gamma_0\,\delta(\tau).

Deux échantillons d'un bruit blanc pris à des instants différents sont donc
décorrélés. Sa puissance moyenne :math:`\gamma_B(0)` est infinie : le bruit
blanc est un modèle idéal, non physique. Dans le cas **gaussien**, la
décorrélation implique l'indépendance.

.. admonition:: Bruit blanc sur une bande limitée

   Un processus blanc sur la bande :math:`[-B, B]` a pour DSP :

   .. math::

      \Gamma_B(\nu) =
      \begin{cases}
         \Gamma_0 & \text{si } |\nu| < B,\\
         0 & \text{sinon,}
      \end{cases}
      \qquad
      \gamma_B(\tau) = 2B\Gamma_0\,\mathrm{sinc}(2B\tau),

   avec :math:`\mathrm{sinc}(x) = \sin(\pi x)/(\pi x)`. Sa puissance
   moyenne :math:`2B\Gamma_0` est finie, et son autocorrélation s'annule
   pour la première fois en :math:`\tau = 1/(2B)`.

.. important::

   La notion de bruit blanc est **indépendante de la loi de probabilité**.
   Un bruit blanc peut être gaussien, uniforme, géométrique, de Rayleigh…
   De même, un bruit gaussien n'est pas nécessairement blanc.

Bruits colorés
~~~~~~~~~~~~~~

.. admonition:: Bruit coloré

   Processus aléatoire dont la DSP est proportionnelle à
   :math:`1/\nu^{\alpha}`, avec :math:`\alpha \in \mathbb{R}`. Toutes les
   fréquences sont présentes, mais pas avec la même énergie.

.. list-table::
   :header-rows: 1
   :widths: 20 15 65

   * - Bruit
     - :math:`\alpha`
     - Comportement
   * - violet
     - :math:`-2`
     - DSP en :math:`\nu^2` : énergie concentrée dans les hautes fréquences
   * - bleu
     - :math:`-1`
     - DSP en :math:`\nu`
   * - blanc
     - :math:`0`
     - DSP constante
   * - rose
     - :math:`1`
     - DSP en :math:`1/\nu` (bruit en :math:`1/f`, ou de scintillation)
   * - rouge (brownien)
     - :math:`2`
     - DSP en :math:`1/\nu^2` : variations lentes, de grande amplitude

.. figure:: ../figures/sa_bruits_colores.png
   :width: 85%

   Réalisations et DSP (en échelle log-log) de bruits colorés. La pente de
   la DSP, en dB par décade, vaut :math:`-10\alpha`.

Rapport signal à bruit
~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Rapport signal à bruit (SNR)

   La qualité d'un signal bruité se mesure par le rapport entre la
   puissance moyenne du signal utile et celle du bruit :

   .. math::

      \mathrm{SNR} = \frac{\bar{P}_s}{\bar{P}_b},
      \qquad
      \mathrm{SNR}_{\mathrm{dB}} = 10\log_{10}\frac{\bar{P}_s}{\bar{P}_b}.

.. admonition:: Exemple 1 · Sinus dans un bruit blanc

   On observe :math:`X(t) = \sin(2\pi\nu_0 t) + B(t)`, où :math:`B` est un
   bruit blanc gaussien centré de variance :math:`\sigma_B^2 = 0{,}25`.

   .. math::

      \mathrm{SNR}_X = 10\log_{10}\frac{1/2}{\sigma_B^2} \approx 3~\mathrm{dB}.

   Après un filtrage passe-bas de fréquence de coupure
   :math:`\nu_c = 75~\mathrm{Hz}`, juste au-dessus de :math:`\nu_0`, la
   puissance du bruit est fortement réduite. On mesure alors
   :math:`\mathrm{SNR}_Y \approx 27{,}5~\mathrm{dB}`.

.. admonition:: Exemple 2 · Bruit de quantification

   On quantifie sur :math:`R` bits un signal
   :math:`s(t) = \sin(2\pi\nu_0 t)`, de puissance :math:`\bar{P}_s = 1/2` :

   .. math::

      s_q(t) = kq \quad\text{si}\quad q\Big(k - \frac{1}{2}\Big) \le s(t) < q\Big(k + \frac{1}{2}\Big),

   où :math:`V` est la dynamique de quantification et :math:`q = V/L` le
   pas, pour :math:`L = 2^R` niveaux. L'erreur de quantification
   :math:`N_q(t) = s_q(t) - s(t)` est modélisée par une variable aléatoire
   uniforme sur :math:`[-q/2, q/2]`, de puissance :math:`q^2/12`. On en
   déduit :

   .. math::

      \mathrm{SNR}_{\mathrm{dB}} \approx 10{,}8 + 10\log_{10}\frac{\bar{P}_s}{V^2} + 6R.

   Chaque bit supplémentaire apporte environ **6 dB** de SNR.

.. admonition:: Exemple 3 · Gain en SNR après filtrage

   Un signal de parole est noyé dans un bruit occupant une bande de
   fréquences distincte (:math:`\mathrm{SNR} \approx 0~\mathrm{dB}`). Le
   gain en SNR obtenu par filtrage passe-bas dépend du type de filtre (RIF
   ou RII), de son ordre et de sa fréquence de coupure : trop haute, elle
   laisse passer le bruit ; trop basse, elle coupe le signal utile. Le
   spectrogramme permet de visualiser les deux composantes et de choisir
   :math:`\nu_c`.

Filtrage linéaire d'un signal aléatoire
---------------------------------------

Le filtrage sert à **atténuer le bruit** ou à **extraire des composantes**
d'un signal. On se limite aux filtres linéaires invariants dans le temps
(LIT).

Rappels sur les filtres LIT
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Réponse impulsionnelle et gain complexe

   - La **réponse impulsionnelle** (RI) :math:`h(t)` est la réponse du
     filtre à une impulsion de Dirac.
   - Le **gain complexe** est sa transformée de Fourier :
     :math:`H(\nu) = \mathrm{TF}\big(h(t)\big)`.
   - La sortie s'obtient par convolution : :math:`y(t) = (x * h)(t)`.

.. admonition:: Filtre linéaire invariant dans le temps

   - linéarité :
     :math:`a_1 x_1(t) + a_2 x_2(t) \xrightarrow{h} a_1 y_1(t) + a_2 y_2(t)` ;
   - invariance : :math:`x(t - \tau) \xrightarrow{h} y(t - \tau)`.

Filtrer un signal aléatoire :math:`X(t)`, c'est filtrer chacune de ses
réalisations : :math:`y_k(t) = (x_k * h)(t)`. La sortie
:math:`Y(t) = (X * h)(t)` est elle-même un signal aléatoire.

Moments en sortie de filtre
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Soit :math:`X` stationnaire à l'ordre 2 et :math:`Y = X * h`.

.. admonition:: Moyenne

   .. math::

      m_Y = H(0)\, m_X,
      \qquad
      H(0) = \int_{\mathbb{R}} h(u)\,\mathrm{d}u.

.. admonition:: Autocorrélation et DSP

   .. math::

      \gamma_Y(\tau) = (h^- * h * \gamma_X)(\tau),
      \qquad
      \Gamma_Y(\nu) = |H(\nu)|^2\,\Gamma_X(\nu),

   où :math:`h^-(\tau) = h^*(-\tau)`.

.. admonition:: Exercice 2.2

   Démontrer l'expression de :math:`\gamma_Y(\tau)` en écrivant
   :math:`Y(t) = \displaystyle\int_{\mathbb{R}} h(u)\, X(t - u)\,\mathrm{d}u`
   et en échangeant espérance et intégrales.

.. admonition:: Intercorrélations entrée/sortie

   .. math::

      \gamma_{YX}(\tau) = (h * \gamma_X)(\tau),
      \qquad
      \gamma_{XY}(\tau) = (h^- * \gamma_X)(\tau),

   .. math::

      \Gamma_{YX}(\nu) = H(\nu)\,\Gamma_X(\nu),
      \qquad
      \Gamma_{XY}(\nu) = H^*(\nu)\,\Gamma_X(\nu).

   Le calcul de :math:`\gamma_{YX}` est direct :

   .. math::

      \gamma_{YX}(t_1, t_2)
      = \mathbb{E}\Big(X^*(t_2)\int_{\mathbb{R}} h(u)\,X(t_1 - u)\,\mathrm{d}u\Big)
      = \int_{\mathbb{R}} h(u)\,\gamma_X(\tau - u)\,\mathrm{d}u,
      \quad \tau = t_1 - t_2.

Pour deux filtres :math:`h_1` et :math:`h_2` attaqués par le même
signal :math:`X`, les sorties :math:`Y_1` et :math:`Y_2` sont stationnaires
à l'ordre 2, et :math:`\gamma_{Y_1Y_2}(\tau) = (h_1 * h_2^- * \gamma_X)(\tau)`.

.. admonition:: Exemple · Filtre RIF du premier ordre

   On filtre un signal à temps discret :math:`X[k]` stationnaire à l'ordre
   2 par la moyenne glissante :math:`Y[k] = \tfrac{1}{2}\big(X[k] + X[k-1]\big)`.

   .. math::

      m_Y = m_X,
      \qquad
      \bar{P}_Y = \frac{1}{2}\big(\gamma_X(0) + \gamma_X(1)\big).

   - si :math:`X` est blanc et centré, :math:`\gamma_X(1) = 0` et
     :math:`\bar{P}_Y = \bar{P}_X/2` : la puissance du bruit est divisée
     par deux ;
   - si :math:`\gamma_X(1) \approx \gamma_X(0)` (signal très corrélé),
     :math:`\bar{P}_Y \approx \bar{P}_X` : le filtre ne réduit pas le bruit.

Filtrage d'un signal gaussien
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Soit :math:`G(t) = \tilde{G}(t) + m_G` un signal gaussien réel stationnaire à
l'ordre 2, où :math:`\tilde{G}` représente les fluctuations et :math:`m_G` le
niveau moyen. On a :

.. math::

   \gamma_G(\tau) = \gamma_{\tilde{G}}(\tau) + m_G^2,
   \qquad
   \Gamma_G(\nu) = \Gamma_{\tilde{G}}(\nu) + m_G^2\,\delta(\nu).

Si les fluctuations sont blanches sur :math:`[-B, B]`,
:math:`\Gamma_G(\nu) = \Gamma_0 + m_G^2\,\delta(\nu)` sur cette bande.

.. admonition:: Sortie d'un filtre attaqué par un signal gaussien

   .. list-table::
      :widths: 30 70

      * - DDP
        - gaussienne
      * - Moyenne
        - :math:`m_Y = H(0)\, m_G`
      * - Puissance moyenne
        - :math:`\bar{P}_Y = \displaystyle\int_{\mathbb{R}}|H(\nu)|^2\,\Gamma_{\tilde{G}}(\nu)\,\mathrm{d}\nu + m_Y^2`
      * - Variance
        - :math:`\sigma_Y^2 = \displaystyle\int_{\mathbb{R}}|H(\nu)|^2\,\Gamma_{\tilde{G}}(\nu)\,\mathrm{d}\nu`
      * - DSP
        - :math:`\Gamma_Y(\nu) = |H(\nu)|^2\,\Gamma_{\tilde{G}}(\nu) + m_Y^2\,\delta(\nu)`

Par exemple, un bruit gaussien de moyenne :math:`m_G = 5` et d'écart type
1, filtré par un passe-bas de fréquence de coupure 10 Hz, garde sa moyenne
(si :math:`H(0) = 1`), mais ses fluctuations sont plus lentes et de plus
faible variance.

.. admonition:: À retenir

   Un filtre LIT **conserve la stationnarité** et **conserve le caractère
   gaussien**. Pour :math:`Y = X * h` :

   .. list-table::
      :widths: 30 70

      * - Moyenne
        - :math:`m_Y = H(0)\, m_X`
      * - Puissance moyenne
        - :math:`\bar{P}_Y = \gamma_Y(0) = \displaystyle\int_{\mathbb{R}}\Gamma_Y(\nu)\,\mathrm{d}\nu`
      * - Autocorrélation
        - :math:`\gamma_Y(\tau) = (h^- * h * \gamma_X)(\tau)`
      * - Intercorrélation E/S
        - :math:`\gamma_{YX}(\tau) = (h * \gamma_X)(\tau)`
      * - DSP
        - :math:`\Gamma_Y(\nu) = |H(\nu)|^2\,\Gamma_X(\nu)`
