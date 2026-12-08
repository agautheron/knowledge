Partie 1 · Synthèse de filtres RIF
==================================

.. admonition:: Objectifs
   :class: objectives

   - Relier réponse impulsionnelle, équation aux différences et fonction de
     transfert d'un filtre numérique.
   - Expliquer l'intérêt de la phase linéaire et la relier à la symétrie de
     la réponse impulsionnelle.
   - Synthétiser un filtre RIF par la méthode des fenêtres, par
     échantillonnage fréquentiel et par l'algorithme de Parks-McClellan.

Diapositives du cours : `diapositives <../slides/partie1/index.html>`__.

Rappels
-------

Filtrer, c'est modifier le contenu d'un signal. Le filtrage numérique
s'applique à des séquences numériques, en entrée comme en sortie. Il est
réalisé soit par un algorithme, soit par un circuit électronique numérique.
Par rapport à l'analogique, il apporte précision, fiabilité, stabilité,
adaptabilité et facilité de commande.

.. admonition:: Réponse impulsionnelle

   La sortie s'obtient par convolution : :math:`y[k] = (x * h)[k]`. La
   réponse impulsionnelle caractérise :

   - la **causalité** : :math:`h[k] = 0` pour :math:`k < 0` ;
   - la **stabilité** : le filtre est stable si et seulement si
     :math:`\sum_k |h[k]| < \infty`.

   Le calcul direct de la convolution n'est possible que pour un filtre à
   réponse impulsionnelle finie (RIF).

.. admonition:: Équation aux différences

   .. math::

      \sum_{k=0}^{N} a_k\, y[n-k] = \sum_{l=0}^{M} b_l\, x[n-l].

   Connaissant les conditions initiales et sous hypothèse de causalité, elle
   permet d'implémenter les filtres RII comme RIF. Elle ne suffit pas, en
   revanche, à caractériser la causalité.

.. admonition:: Fonction de transfert

   La fonction de transfert est la transformée en :math:`z` de la réponse
   impulsionnelle. La TZ transformant la convolution en produit,
   :math:`Y(z) = H(z)\,X(z)`. En prenant la TZ de l'équation aux
   différences :

   .. math::

      H(z) = \frac{Y(z)}{X(z)} = \frac{\sum_{l=0}^{M} b_l\, z^{-l}}{\sum_{k=0}^{N} a_k\, z^{-k}}.

.. admonition:: Exercice 1.1

   Donner l'équation aux différences correspondant à la fonction de
   transfert :math:`H(z) = \dfrac{z + 2}{z^2 - z - 1}`.

Objectifs de la synthèse
~~~~~~~~~~~~~~~~~~~~~~~~

Synthétiser un filtre, c'est le construire à partir du **profil
fréquentiel désiré** (le gabarit), c'est-à-dire obtenir les coefficients
:math:`a_k` et :math:`b_l` de la fonction de transfert et de l'équation aux
différences, écrite sous forme récursive (avec :math:`a_0 = 1`) :

.. math::

   y[n] = -\sum_{k=1}^{N} a_k\, y[n-k] + \sum_{l=0}^{M} b_l\, x[n-l].

On peut synthétiser un filtre **RIF** (:math:`a_k = 0` pour :math:`k \ge 1`)
ou **RII**. Les méthodes sont radicalement différentes ; le choix dépend de
l'allure de phase souhaitée, de la complexité d'implémentation et de la
sélectivité fréquentielle.

Filtres RIF à phase linéaire
----------------------------

Intérêt de la phase linéaire
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

On écrit le gain complexe sous la forme

.. math::

   H(f) = |H(f)|\,e^{i\Phi(f)} = H_r(f)\,e^{i\theta(f)},

où :math:`H_r(f)` est réel mais pas nécessairement positif. Autoriser des
valeurs négatives permet d'éliminer les sauts de phase de :math:`\pi` dans
:math:`\Phi(f)`.

Un filtre est **à phase linéaire** si :math:`\theta(f) = 2\pi\alpha f`, avec
:math:`\alpha \in \mathbb{R}`. Alors :math:`Y(f) = X_r(f)\,e^{2i\pi\alpha f}`,
avec :math:`X_r = X\,H_r`, et dans le domaine temporel
:math:`y[n] = x_r[n + \alpha]` : toutes les fréquences subissent le **même
retard**. Dans la bande passante (:math:`H_r = 1`), le signal n'est pas
déformé : :math:`y[n] = x[n + \alpha]`. :math:`-\alpha` est le **temps de
propagation** du filtre.

Phase linéaire et symétrie
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Phase linéaire et réponse impulsionnelle symétrique

   Un filtre RIF de longueur :math:`M` est à phase linéaire si sa réponse
   impulsionnelle est **symétrique** ou **antisymétrique** :

   .. math::

      h[n] = \pm h[M - 1 - n].

   Si :math:`M` est pair, l'axe de symétrie passe entre les deux
   échantillons centraux.

Pour une RI symétrique de longueur paire, on regroupe les termes deux à
deux, puis on pose :math:`z = e^{2i\pi f}` :

.. math::

   H(z) &= z^{-\frac{M-1}{2}}\sum_{n=0}^{M/2-1} h[n]\Big(z^{\frac{M-1}{2}-n} + z^{-(\frac{M-1}{2}-n)}\Big),\\
   H(f) &= e^{-i\pi f(M-1)}\underbrace{\sum_{n=0}^{M/2-1} 2h[n]\cos\Big(2\pi f\big(\tfrac{M-1}{2} - n\big)\Big)}_{H_r(f)}.

La phase est linéaire et le retard vaut :math:`(M-1)/2` échantillons. Le
même calcul pour les autres symétries donne quatre familles, qui se
distinguent par les valeurs imposées en :math:`f = 0` et :math:`f = 1/2` :

.. list-table::
   :header-rows: 1

   * - Type
     - Symétrie
     - Longueur :math:`M`
     - Contraintes
     - Filtres possibles
   * - I
     - symétrique
     - impaire
     - aucune
     - tous
   * - II
     - symétrique
     - paire
     - :math:`H_r(1/2) = 0`
     - pas de passe-haut
   * - III
     - antisymétrique
     - impaire
     - :math:`H_r(0) = H_r(1/2) = 0`
     - passe-bande uniquement
   * - IV
     - antisymétrique
     - paire
     - :math:`H_r(0) = 0`
     - pas de passe-bas

.. admonition:: Exercice 1.2

   Retrouver les contraintes des types II, III et IV à partir de
   l'expression de :math:`H_r(f)` pour chaque symétrie.

.. admonition:: Exemple · Synthèse simplifiée

   On cherche un filtre RIF de longueur :math:`M = 4` tel que
   :math:`H_r(0) = 1` et :math:`H_r(1/4) = 1/2`. Comme :math:`M` est pair et
   :math:`H_r(0) \ne 0`, la RI est nécessairement symétrique :

   .. math::

      H_r(f) = 2\sum_{n=0}^{1} h[n]\cos\Big(2\pi f\big(\tfrac{3}{2} - n\big)\Big).

   Les deux contraintes donnent un système de deux équations à deux
   inconnues :math:`h[0]` et :math:`h[1]` ; on en déduit :math:`h[2]` et
   :math:`h[3]` par symétrie.

Position des zéros
~~~~~~~~~~~~~~~~~~

Pour une RI symétrique de longueur paire,
:math:`H(z^{-1}) = z^{M-1}H(z)` : si :math:`z_k` est un zéro, :math:`z_k^{-1}`
l'est aussi. Ce résultat se généralise aux autres symétries.

.. admonition:: À retenir · Zéros d'un RIF à phase linéaire

   - Les zéros réels vont par paires :math:`\{z_k, z_k^{-1}\}`.
   - La RI étant réelle, les conjugués des zéros complexes sont aussi des
     zéros. Les zéros complexes vont donc par quatre :
     :math:`\{z_k, z_k^{-1}, z_k^*, (z_k^{-1})^*\}`.

Méthode des fenêtres
--------------------

.. admonition:: Principe

   1. Définir le gain complexe idéal :math:`H_d(f)` (le gabarit).
   2. Calculer la RI idéale :math:`h_d[n]` par TFTD inverse.
   3. La tronquer par une fenêtre :math:`w[n]` de longueur :math:`M` :

   .. math::

      h[n] = h_d[n]\,w[n]
      \quad\Longleftrightarrow\quad
      H(f) = (H_d * W)(f).

   La convolution par :math:`W(f)` dégrade le profil idéal : le lobe
   principal élargit la transition, les lobes secondaires créent des
   oscillations.

Pour la fenêtre rectangulaire,
:math:`W(f) = e^{-i\pi f(M-1)}\dfrac{\sin(\pi fM)}{\sin(\pi f)}`. Les autres
fenêtres (Hann, Blackman, Blackman-Harris, Kaiser…) réduisent les lobes
secondaires au prix d'un lobe principal plus large.

.. figure:: ../figures/sf_fenetres.png
   :width: 90%

   Quelques fenêtres de longueur :math:`M = 31` et le module de leur spectre
   (en dB).

.. admonition:: Exemple · Passe-bas à phase linéaire

   On impose :math:`H_d(f) = e^{-i\pi f(M-1)}` pour :math:`|f| < f_c`, et 0
   ailleurs. La TFTD inverse donne :

   .. math::

      h_d[n] = \frac{\sin\big(2\pi f_c\,(n - \frac{M-1}{2})\big)}{\pi\,(n - \frac{M-1}{2})},
      \qquad
      h_d\Big[\frac{M-1}{2}\Big] = 2f_c \quad (M \text{ impair}).

   On obtient :math:`h[n]` en multipliant par une fenêtre de longueur
   :math:`M`.

.. figure:: ../figures/sf_passe_bas_fenetre.png
   :width: 90%

   Passe-bas synthétisé par la méthode des fenêtres
   (:math:`f_c = 0{,}15`). À gauche, effet de la longueur :math:`M` avec une
   fenêtre rectangulaire : la transition se raidit, mais l'oscillation près
   de la coupure (phénomène de Gibbs) ne diminue pas. À droite, effet de la
   forme de la fenêtre (:math:`M = 31`).

- Augmenter :math:`M` réduit la largeur de transition, pas l'amplitude des
  oscillations.
- Changer de fenêtre réduit les oscillations, mais élargit la transition.

Échantillonnage fréquentiel
---------------------------

On écrit :math:`H(f)` en fonction de :math:`h[n]`, puis on impose ses
valeurs en :math:`M` fréquences régulièrement espacées
:math:`f_k = (k + \alpha)/M`, avec :math:`\alpha = 0` ou :math:`1/2`. On
obtient un système de :math:`M` équations à :math:`M` inconnues. Grâce à la
symétrie, :math:`M/2` fréquences suffisent pour une RI symétrique de
longueur paire. Entre les points imposés, le gain n'est pas contrôlé.

Synthèse à oscillations contrôlées (Parks-McClellan)
----------------------------------------------------

.. admonition:: Filtre équiondulation (*equiripple*)

   Proposé par J. H. McClellan et T. W. Parks en 1972, ce filtre minimise le
   **maximum de l'écart** au gabarit idéal (approximation minimax). Ses
   oscillations ont la **même amplitude** dans chaque bande.

On spécifie :

- la longueur :math:`M` ;
- les bornes des bandes passantes (:math:`f_p`) et atténuées
  (:math:`f_a`), séparées par une bande de transition ;
- le gain désiré dans chaque bande (et éventuellement un poids).

Tous les types de filtres peuvent être réalisés, avec un très bon contrôle
des fréquences critiques. En revanche, l'amplitude des oscillations n'est
pas contrôlée directement.

.. admonition:: Théorème d'équioscillation de Tchebychev

   Soit :math:`f` continue sur :math:`[a, b]`. Parmi les polynômes de degré
   au plus :math:`n`, :math:`g` minimise :math:`\|f - g\|_\infty` si et
   seulement s'il existe :math:`n + 2` points
   :math:`a \le x_0 < \dots < x_{n+1} \le b` tels que
   :math:`f(x_i) - g(x_i) = \sigma(-1)^i\|f - g\|_\infty`, avec
   :math:`\sigma = \pm 1`.

Comme :math:`H_r(f)` est un polynôme en :math:`\cos(2\pi f)`, ce théorème
garantit l'existence et l'unicité du filtre optimal. L'**algorithme de
Remez** le calcule itérativement :

1. choisir :math:`n + 2` fréquences initiales ;
2. calculer l'écart :math:`\delta` et la fonction d'erreur pondérée
   :math:`E(f) = W(f)\big(H(f) - D(f)\big)` ;
3. remplacer les fréquences par les :math:`n + 2` extrema alternés les plus
   grands de :math:`E(f)` ;
4. recommencer jusqu'à ce que le critère d'équioscillation soit vérifié,
   puis calculer les coefficients (par TFD inverse, ou par l'algorithme de
   Clenshaw pour évaluer les polynômes de Tchebychev de façon robuste).

.. admonition:: Estimation de l'ordre (formule de Kaiser)

   Pour un passe-bas d'oscillations :math:`\delta_p` (bande passante) et
   :math:`\delta_a` (bande atténuée) :

   .. math::

      \hat{M} = \left\lceil\frac{-20\log_{10}\sqrt{\delta_a\delta_p} - 13}{14{,}6\,|f_a - f_p|}\right\rceil + 1.

   La longueur nécessaire est inversement proportionnelle à la largeur de
   transition, et croît quand on réduit les oscillations.

.. admonition:: Exercice 1.3

   On veut un passe-bas avec :math:`f_p = 0{,}20`, :math:`f_a = 0{,}23` et
   :math:`\delta_p = \delta_a = 0{,}01`. Estimer la longueur nécessaire.
   Que devient-elle si :math:`f_a = 0{,}26` ?

.. figure:: ../figures/sf_remez.png
   :width: 90%

   Passe-bas équiondulation obtenu par l'algorithme de Parks-McClellan
   (``scipy.signal.remez``), avec :math:`f_p = 0{,}20` et
   :math:`f_a = 0{,}26`.

.. admonition:: À retenir

   **Filtres RIF**

   - Ils peuvent avoir une phase linéaire.
   - Ils sont toujours stables.
   - Sans récursivité, les erreurs numériques ne se propagent pas.
   - Ils sont moins efficaces qu'un RII de mêmes caractéristiques (ordre
     plus élevé).

   **Méthodes de synthèse** : fenêtres, échantillonnage fréquentiel,
   Parks-McClellan (Remez).
