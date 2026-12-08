Chapitre 3 · Estimation
=======================

.. admonition:: Objectifs
   :class: objectives

   - Définir un estimateur et évaluer ses performances : biais, variance,
     erreur quadratique moyenne, précision, résolution fréquentielle.
   - Estimer la DDP, la moyenne et l'autocorrélation d'un signal aléatoire à
     partir d'une seule réalisation.
   - Comparer les estimateurs spectraux simple, moyenné et de Welch, et
     choisir leurs paramètres.

Diapositives du cours : `diapositives <../slides/estimation/index.html>`__.

Pourquoi estimer ?
------------------

Les outils du chapitre précédent supposent connues les lois de probabilité
du signal. En pratique, on n'a accès qu'à des **réalisations**, souvent
une seule, et en nombre fini d'échantillons. Quand on ne sait pas calculer,
on estime.

.. admonition:: Estimateur et estimation

   Un **estimateur** :math:`\hat{\theta}` de :math:`\theta` est une
   transformation :math:`T` portant sur les observations disponibles de
   :math:`X(t)`. Il fournit en sortie une **estimation** :math:`\hat{\theta}`
   de la caractéristique inconnue :math:`\theta`.

Par exemple, pour estimer la moyenne statistique
:math:`\theta = \mathbb{E}\big(X(t_0)\big)`, on peut moyenner les valeurs de
:math:`K` réalisations à l'instant :math:`t_0` :

.. math::

   \hat{\theta} = \frac{1}{K}\sum_{k=0}^{K-1} x_k(t_0).

Si l'on ne dispose que d'une réalisation et que le signal est stationnaire et
ergodique, on moyenne plutôt dans le temps :
:math:`\hat{m}_X = \frac{1}{N}\sum_{n=0}^{N-1} x_k[n]`. Le résultat dépend
alors de la réalisation utilisée.

.. admonition:: Hypothèses d'estimation

   - On suppose que :math:`X` est **réel, stationnaire et ergodique**.
   - L'estimation :math:`\hat{\theta}` est une **variable aléatoire**,
     puisqu'elle dépend des réalisations utilisées pour l'obtenir.
   - On écrit donc les estimateurs directement à partir du signal aléatoire
     :math:`X[n]`, plutôt qu'à partir d'une de ses réalisations
     :math:`x_k[n]`. Par exemple,
     :math:`\hat{m}_X = \frac{1}{N}\sum_{n=0}^{N-1} X[n]`.

Mesures de performance d'un estimateur
--------------------------------------

On veut une estimation aussi proche que possible de la vraie valeur. Comme
:math:`\hat{\theta}` est une variable aléatoire, on compare les estimateurs
à l'aide de critères statistiques.

.. admonition:: Biais

   Le **biais** est l'écart entre l'estimation moyenne et la vraie valeur :

   .. math::

      \mathrm{Biais}(\hat{\theta}) = \mathbb{E}(\hat{\theta}) - \theta.

   Un estimateur est **non biaisé** si son biais est nul, et
   **asymptotiquement non biaisé** si son biais tend vers 0 quand le nombre
   d'échantillons :math:`N` tend vers l'infini.

.. admonition:: Erreur quadratique moyenne (MSE)

   La MSE mesure la dispersion des estimations autour de la vraie valeur :

   .. math::

      \mathrm{MSE}(\hat{\theta}) = \mathbb{E}\big((\hat{\theta} - \theta)^2\big).

.. admonition:: Variance d'estimation

   La variance mesure la dispersion des estimations autour de leur
   moyenne :

   .. math::

      V(\hat{\theta}) = \mathbb{E}\Big(\big(\hat{\theta} - \mathbb{E}(\hat{\theta})\big)^2\Big)
      = \mathbb{E}(\hat{\theta}^2) - \mathbb{E}(\hat{\theta})^2.

   Un estimateur est **à variance minimale** si sa variance est inférieure
   ou égale à celle de tout autre estimateur de la même classe. Si
   l'estimateur est non biaisé, :math:`\mathrm{MSE}(\hat{\theta}) = V(\hat{\theta})`.

.. figure:: ../figures/sa_biais_variance.png
   :width: 80%

   DDP de deux estimateurs d'un même paramètre :math:`\theta` :
   :math:`\hat{\theta}_1` est légèrement biaisé mais peu dispersé,
   :math:`\hat{\theta}_2` est sans biais mais très dispersé.

.. important::

   Un estimateur peu biaisé mais de variance très faible peut être préféré à
   un estimateur sans biais mais de grande variance.

.. admonition:: Exercice 3.1

   Montrer que
   :math:`\mathrm{MSE}(\hat{\theta}) = \mathrm{Biais}(\hat{\theta})^2 + V(\hat{\theta})`.

.. admonition:: Précision d'estimation

   Pour résumer biais et variance en un seul score, on définit la
   **précision d'estimation** :

   .. math::

      \varepsilon_{\hat{\theta}} = \frac{V(\hat{\theta})}{\mathbb{E}(\hat{\theta})^2}.

   Plus :math:`\varepsilon_{\hat{\theta}}` est petit, plus l'estimation est
   précise.

.. admonition:: Résolution fréquentielle

   Pour les estimateurs spectraux uniquement, la **résolution
   fréquentielle** :math:`\Delta f` est l'aptitude à séparer deux
   composantes fréquentielles proches. Pour un signal de durée :math:`D`
   (limité par une fenêtre rectangulaire), elle est de l'ordre de
   :math:`1/D`.

Un « bon » estimateur est donc (asymptotiquement) non biaisé, de variance
faible, de précision grande (:math:`\varepsilon_{\hat{\theta}}` petit) et,
s'il s'agit d'un estimateur spectral, de résolution fréquentielle fine.

Estimation des caractéristiques temporelles
-------------------------------------------

Estimateur de la DDP
~~~~~~~~~~~~~~~~~~~~

.. admonition:: Histogramme normalisé

   Soit :math:`X` dont on possède :math:`n` échantillons, et :math:`\Delta` la
   largeur des classes :math:`\{c_i\}`. Si :math:`N_i` est le nombre
   d'échantillons tombant dans la classe :math:`c_i`, l'**histogramme
   normalisé**

   .. math::

      H_i = \frac{N_i}{n\Delta}

   est un estimateur de la DDP :math:`f_X(c_i)`.

Quand :math:`\Delta \to 0`, cet estimateur est non biaisé. Sa variance

.. math::

   V(H_i) = \frac{f_X(c_i)}{n\Delta}\big(1 - \Delta f_X(c_i)\big)

tend vers 0 quand :math:`n` augmente. Ces deux résultats sont démontrés dans
la première séance du projet.

.. list-table:: Effet de la largeur des classes, à :math:`n` fixé
   :header-rows: 1

   * -
     - Biais
     - Variance
   * - :math:`\Delta` petit
     - diminue
     - augmente
   * - :math:`\Delta` grand
     - augmente
     - diminue

Il faut donc choisir :math:`\Delta` pour trouver un **compromis entre biais
et variance**.

Estimateur de la moyenne
~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Estimateur de la moyenne

   .. math::

      \hat{m}_X = \frac{1}{N}\sum_{n=0}^{N-1} X[n].

   - Il est **non biaisé** : par linéarité de l'espérance et stationnarité,
     :math:`\mathbb{E}(\hat{m}_X) = m_X`.
   - Si les :math:`X[n]` sont indépendants et identiquement distribués, sa
     **variance** :math:`V(\hat{m}_X) = V(X)/N` tend vers 0.
   - Sa **précision** vaut
     :math:`\varepsilon_{\hat{m}_X} = \dfrac{1}{N}\dfrac{V(X)}{m_X^2}`, qui
     tend vers 0.

.. admonition:: Exercice 3.2

   Démontrer l'expression de :math:`V(\hat{m}_X)`, en précisant à quel
   endroit l'hypothèse d'indépendance est utilisée.

Estimateurs de l'autocorrélation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Deux estimateurs de l'autocorrélation

   Pour :math:`0 \le k \le N - 1` (et par symétrie
   :math:`\hat{\gamma}[-k] = \hat{\gamma}[k]`) :

   .. math::

      \hat{\gamma}_1[k] = \frac{1}{N - k}\sum_{l=k}^{N-1} X[l]\,X[l-k],
      \qquad
      \hat{\gamma}_2[k] = \frac{1}{N}\sum_{l=k}^{N-1} X[l]\,X[l-k].

Comme :math:`\mathbb{E}\Big(\sum_{l=k}^{N-1} X[l]\,X[l-k]\Big) = (N - k)\gamma_X[k]`,
on obtient, pour :math:`|k| \le N - 1` :

.. math::

   \mathbb{E}(\hat{\gamma}_1[k]) = \gamma_X[k],
   \qquad
   \mathbb{E}(\hat{\gamma}_2[k]) = \Big(1 - \frac{|k|}{N}\Big)\gamma_X[k].

L'estimateur :math:`\hat{\gamma}_1` est **non biaisé**. L'estimateur
:math:`\hat{\gamma}_2` est **biaisé**, de biais
:math:`-\frac{|k|}{N}\gamma_X[k]`, mais ce biais est négligeable pour
:math:`|k| \ll N` et tend vers 0 quand :math:`N \to \infty`.

Pour la variance, on remarque que
:math:`\hat{\gamma}_2[k] = \frac{N - |k|}{N}\hat{\gamma}_1[k]`, donc
:math:`V(\hat{\gamma}_2[k]) = \big(\frac{N - |k|}{N}\big)^2 V(\hat{\gamma}_1[k])`.

- autour de :math:`k = 0`, les deux estimateurs moyennent beaucoup de
  termes : leur variance est petite ;
- aux extrémités :math:`k \approx \pm(N - 1)`, :math:`\hat{\gamma}_1`
  moyenne très peu de termes et sa variance est grande, tandis que
  :math:`V(\hat{\gamma}_2[k]) \approx V(\hat{\gamma}_1[k])/N^2` reste petite.

C'est pourquoi on utilise le plus souvent :math:`\hat{\gamma}_2`.

Synthèse
~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 16 28 28 28

   * -
     - Moyenne :math:`\hat{m}_X`
     - Autocorrélation :math:`\hat{\gamma}_1`
     - Autocorrélation :math:`\hat{\gamma}_2`
   * - Biais
     - 0
     - 0
     - :math:`-\frac{|k|}{N}\gamma_X[k]`
   * - Variance
     - tend vers 0
     - petite pour :math:`k \approx 0`, grande pour
       :math:`k \approx \pm(N-1)`
     - petite
   * - Précision
     - tend vers 0
     - –
     - –

Estimation des caractéristiques spectrales
------------------------------------------

On travaille en **fréquence réduite** :math:`f`, avec :math:`|f| \le 1/2`.

Estimateur spectral simple (périodogramme)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Estimateur spectral simple

   Par Wiener-Khintchine, on peut estimer l'autocorrélation puis en
   calculer la TF : :math:`\hat{\Gamma}_1(f) = \mathrm{TF}\big(\hat{\gamma}[k]\big)`.
   Cette démarche est coûteuse. Avec l'estimateur biaisé
   :math:`\hat{\gamma}_2`, on montre qu'elle revient à calculer la DSE
   d'une réalisation, divisée par :math:`N` :

   .. math::

      \hat{\Gamma}_1(f) = \frac{1}{N}\Big|\sum_{n=0}^{N-1} X[n]\,e^{-2i\pi nf}\Big|^2
      = \frac{1}{N}\big|\mathrm{TF}(X[n])\big|^2.

En pratique, on calcule une TF sur :math:`N_{\mathrm{fft}}` points, puis on
prend le module au carré divisé par :math:`N`.

- **Biais.** L'estimateur est biaisé, mais asymptotiquement non biaisé :

  .. math::

     \mathrm{Biais}\big(\hat{\Gamma}_1(f)\big) = (W_B^N * \Gamma_X)(f) - \Gamma_X(f),

  où :math:`W_B^N` est le spectre de la fenêtre de Bartlett (triangle) de
  longueur :math:`N`. Quand :math:`N \to \infty`, ce spectre devient très
  étroit, et :math:`\mathbb{E}\big(\hat{\Gamma}_1(f)\big) \to \Gamma_X(f)`.
- **Variance.** Si :math:`X` est gaussien, centré, et que sa DSP est à
  large bande devant :math:`W_B^N`, alors
  :math:`V\big(\hat{\Gamma}_1(f)\big) \to \Gamma_X^2(f)` : la variance **ne
  diminue pas** quand :math:`N` augmente.
- **Précision.** :math:`\varepsilon_{\hat{\Gamma}_1} \to 1`.
- **Résolution.** :math:`\Delta f \propto 1/N`.

.. important::

   L'estimateur spectral simple a une bonne résolution, mais c'est une
   estimation de **très mauvaise qualité** : allonger le signal n'en réduit
   pas la variance.

Estimateur spectral moyenné (Bartlett)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pour diminuer la variance, on **moyenne plusieurs estimations
indépendantes**, que l'on crée artificiellement à partir d'une seule
réalisation.

.. admonition:: Estimateur spectral moyenné

   - On découpe :math:`X` en :math:`L` tronçons consécutifs :math:`X_\ell`
     de :math:`M` points.
   - On calcule l'estimateur simple sur chaque tronçon.
   - On moyenne les :math:`L` estimations :

   .. math::

      \hat{\Gamma}_2(f) = \frac{1}{L}\sum_{\ell=1}^{L}\frac{1}{M}\big|\mathrm{TF}(X_\ell)\big|^2.

- **Biais.** :math:`\mathrm{Biais}\big(\hat{\Gamma}_2(f)\big) = (W_B^M * \Gamma_X)(f) - \Gamma_X(f)`.
  Le spectre de la fenêtre de Bartlett sur :math:`M < N` points est plus
  large que sur :math:`N` points : à :math:`N` donné, le biais de
  :math:`\hat{\Gamma}_2` est plus important que celui de :math:`\hat{\Gamma}_1`.
- **Variance.** Si les tronçons sont non corrélés,
  :math:`V\big(\hat{\Gamma}_2(f)\big) \approx \frac{1}{L}V\big(\hat{\Gamma}_1(f)\big) \to \Gamma_X^2(f)/L`.
- **Précision.** :math:`\varepsilon_{\hat{\Gamma}_2} \to 1/L`.
- **Résolution.** :math:`\Delta f \propto 1/M`.

.. list-table:: Effet du nombre de tronçons, à :math:`N = LM` fixé
   :header-rows: 1

   * -
     - Variance
     - Biais
   * - :math:`L` grand
     - diminue
     - augmente
   * - :math:`L` petit
     - augmente
     - diminue

Là encore, il faut choisir :math:`L` pour trouver un compromis entre biais
et variance.

Estimateur de Welch
~~~~~~~~~~~~~~~~~~~

Pour garder une variance faible tout en réduisant le biais, il faut
augmenter la taille :math:`M` des tronçons et utiliser une fenêtre dont le
spectre est naturellement concentré. L'estimateur de Welch apporte deux
modifications à l'estimateur moyenné :

.. admonition:: Estimateur spectral de Welch

   - On découpe :math:`X` en :math:`L` tronçons de :math:`M` points **qui
     se recouvrent**.
   - On **pondère** chaque tronçon par une fenêtre :math:`h^M` de taille
     :math:`M` (Hann, Blackman…).
   - On moyenne les périodogrammes :

   .. math::

      \hat{\Gamma}_3(f) = \frac{1}{L}\sum_{\ell=1}^{L}\frac{1}{Mu}\big|\mathrm{TF}(h^M \times X_\ell)\big|^2,
      \qquad
      u = \frac{1}{M}\sum_{m=0}^{M-1}\big(h^M[m]\big)^2,

   où :math:`u` normalise la puissance de la fenêtre.

- **Biais.** :math:`\mathrm{Biais}\big(\hat{\Gamma}_3(f)\big) = (W^M * \Gamma_X)(f) - \Gamma_X(f)`,
  avec :math:`W^M = |H^M(f)|^2/(Mu)` le spectre de la fenêtre choisie. Une
  fenêtre à lobes secondaires faibles réduit les fuites spectrales.
- **Variance.** Si :math:`X` est gaussien, centré, blanc et sans
  recouvrement,
  :math:`V\big(\hat{\Gamma}_3(f)\big) \approx \frac{1}{L}V\big(\hat{\Gamma}_1(f)\big) \to \Gamma_X^2(f)/L`.
- **Précision.** Si :math:`\Gamma_X` est plat dans la bande de
  :math:`W^M`, :math:`\varepsilon_{\hat{\Gamma}_3} \to 1/L`.
- **Résolution.** Pour une fenêtre rectangulaire,
  :math:`\Delta f \propto 1/M`. Elle est un peu moins bonne pour les autres
  fenêtres, dont le lobe principal est plus large.

Le recouvrement permet, à :math:`N` donné, d'utiliser à la fois des tronçons
plus longs (:math:`M_3 > M_2`) et plus nombreux (:math:`L_3 > L_2`) qu'avec
l'estimateur moyenné.

.. figure:: ../figures/sa_estimateurs_dsp.png
   :width: 90%

   DSP d'un bruit coloré estimée par le périodogramme, l'estimateur moyenné
   et l'estimateur de Welch, comparée à la DSP théorique.

.. admonition:: À retenir

   .. list-table::
      :header-rows: 1

      * -
        - Simple :math:`\hat{\Gamma}_1`
        - Moyenné :math:`\hat{\Gamma}_2`
        - Welch :math:`\hat{\Gamma}_3`
      * - Biais
        - moyen
        - fort
        - faible
      * - Variance
        - forte (:math:`\Gamma_X^2`)
        - réduite (:math:`\Gamma_X^2/L`)
        - réduite (:math:`\Gamma_X^2/L_3`)
      * - Résolution
        - fine (:math:`1/N`)
        - moyenne (:math:`1/M`)
        - assez fine (:math:`1/M_3`)

   En pratique, l'estimateur de Welch est le plus utilisé
   (``scipy.signal.welch`` en Python, ``pwelch`` en MATLAB).
