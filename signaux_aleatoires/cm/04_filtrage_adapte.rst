Chapitre 4 · Filtrage adapté : détecter un signal noyé dans le bruit
====================================================================

.. admonition:: Objectifs
   :class: objectives

   - Formuler un problème de détection sous forme de deux hypothèses.
   - Comparer les approches naïves de détection (autocorrélation, détection
     synchrone).
   - Établir le filtre adapté, qui maximise le SNR en sortie, pour un bruit
     blanc, coloré ou quelconque.

Diapositives du cours : `diapositives <../slides/filtrage/index.html>`__.

Problème de détection
---------------------

Dans de nombreuses applications, un signal utile de faible puissance est
noyé dans un bruit beaucoup plus puissant
(:math:`\bar{P}_B \gg \bar{P}_s`) :

- symboles d'une modulation numérique ;
- échos sonar ou radar ;
- ondes gravitationnelles ;
- impulsions en électrophysiologie…

Le but n'est pas de reconstruire le signal, mais d'**établir s'il est
présent** dans l'observation.

.. admonition:: Hypothèses de détection

   Soit :math:`s(t)` un signal **certain et connu** (le motif) et
   :math:`B(t)` un bruit stationnaire de DSP :math:`\Gamma_B(\nu)`,
   décorrélé de :math:`s(t)`. On observe un signal aléatoire :math:`X(t)`
   qui vérifie l'une des deux hypothèses :

   .. math::

      \begin{cases}
         (\mathcal{H}_0) & X(t) = B(t) \quad \text{(bruit seul)},\\
         (\mathcal{H}_1) & X(t) = s(t) + B(t) \quad \text{(signal + bruit)}.
      \end{cases}

   On veut décider entre :math:`(\mathcal{H}_0)` et :math:`(\mathcal{H}_1)`.

La **chaîne de détection** comprend deux étapes :

1. un **filtre de détection** :math:`h(t)`, qui produit
   :math:`Y(t) = B_h(t)` sous :math:`(\mathcal{H}_0)` et
   :math:`Y(t) = s_h(t) + B_h(t)` sous :math:`(\mathcal{H}_1)`. Il doit
   **augmenter le contraste** entre le signal et le bruit ;
2. une **décision**, en général par seuillage de :math:`|Y(t)|` ou de son
   enveloppe.

.. important::

   :math:`Y(t)` n'est **pas** une version débruitée de :math:`X(t)`. Il ne
   permet ni de retrouver :math:`s(t)`, ni de le caractériser, seulement de
   **détecter sa présence**.

Approches naïves de détection
-----------------------------

L'intercorrélation mesure la similarité entre deux signaux. On suppose ici
le bruit ergodique et non périodique, et l'on travaille sur une réalisation
:math:`x(t)` de l'observation.

Autocorrélation de l'observation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

On corrèle l'observation avec elle-même :

.. math::

   \gamma_x(\tau) = \int_{\mathbb{R}} x(t)\,x^*(t - \tau)\,\mathrm{d}t
   = \big(x(t) * x^*(-t)\big)(\tau).

C'est un filtrage de :math:`x` par le filtre de RI :math:`x^*(-t)`.

- Sous :math:`(\mathcal{H}_0)`, :math:`\gamma_x = \gamma_b` est
  négligeable, sauf au voisinage de 0.
- Sous :math:`(\mathcal{H}_1)`,
  :math:`\gamma_x = \gamma_s + \gamma_{sb} + \gamma_{bs} + \gamma_b \approx \gamma_s`
  pour :math:`\tau` supérieur au rayon de corrélation du bruit : la
  corrélation reste significative en dehors de 0.

Cette méthode est simple et ne demande aucun a priori sur le motif. Mais
elle suppose le bruit ergodique et elle est peu robuste aux faibles SNR.

Détection synchrone
~~~~~~~~~~~~~~~~~~~

On corrèle l'observation avec un signal périodique
:math:`s_P(t) = \sin(2\pi\nu_P t)` dont on fait varier la fréquence :

.. math::

   \gamma_{xs_P}(\tau) = \int_{\mathbb{R}} x(t)\,s_P^*(t - \tau)\,\mathrm{d}t
   = \big(x(t) * s_P^*(-t)\big)(\tau).

:math:`\gamma_{xs_P}` est maximale lorsque :math:`\nu_P` coïncide avec la
fréquence fondamentale de :math:`s(t)`. Cette méthode reste simple et sans a
priori sur le motif. En revanche, elle suppose le bruit ergodique, oblige à
tester plusieurs fréquences et ne convient pas aux signaux non périodiques.

Filtrage adapté
---------------

.. admonition:: Filtre adapté (*matched filter*)

   Le filtre adapté est le filtre de détection qui **maximise le rapport
   signal à bruit en sortie** à un instant :math:`t_0`. Il exploite la
   connaissance du motif :math:`s(t)` et des propriétés du bruit
   :math:`B(t)`.

Le SNR en sortie, à l'instant :math:`t_0`, s'écrit :

.. math::

   \eta = \frac{P_{s_h}(t_0)}{\bar{P}_{B_h}},
   \qquad
   P_{s_h}(t_0) = |s_h(t_0)|^2
   = \Big|\int_{\mathbb{R}} H(\nu)\,S(\nu)\,e^{2i\pi\nu t_0}\,\mathrm{d}\nu\Big|^2.

Cas d'un bruit blanc
~~~~~~~~~~~~~~~~~~~~

Si :math:`\Gamma_B(\nu) = \Gamma_0`, la puissance du bruit en sortie vaut

.. math::

   \bar{P}_{B_h} = \int_{\mathbb{R}}|H(\nu)|^2\,\Gamma_B(\nu)\,\mathrm{d}\nu
   = \Gamma_0\int_{\mathbb{R}}|H(\nu)|^2\,\mathrm{d}\nu,

et le SNR devient

.. math::

   \eta = \frac{\Big|\displaystyle\int_{\mathbb{R}} H(\nu)\,S(\nu)\,e^{2i\pi\nu t_0}\,\mathrm{d}\nu\Big|^2}
               {\Gamma_0\displaystyle\int_{\mathbb{R}}|H(\nu)|^2\,\mathrm{d}\nu}.

Pour le maximiser, on utilise l'**inégalité de Cauchy-Schwarz** :

.. math::

   \frac{\Big|\displaystyle\int F(x)\,G^*(x)\,\mathrm{d}x\Big|^2}{\displaystyle\int |F(x)|^2\,\mathrm{d}x}
   \le \int |G(x)|^2\,\mathrm{d}x,

avec égalité si et seulement si :math:`F = k_1 G`.

.. admonition:: Exercice 4.1

   En identifiant :math:`F(\nu) = \sqrt{\Gamma_0}\,H(\nu)` et
   :math:`G^*(\nu) = \frac{1}{\sqrt{\Gamma_0}}S(\nu)\,e^{2i\pi\nu t_0}`,
   établir le gain complexe optimal :math:`H_{\mathrm{opt}}(\nu)`, puis la
   réponse impulsionnelle :math:`h_{\mathrm{opt}}(t)` et le SNR maximal
   :math:`\eta_{\max}` donnés ci-dessous.

.. admonition:: Filtre adapté en présence d'un bruit blanc

   .. list-table::
      :widths: 30 70

      * - Gain complexe
        - :math:`H_{\mathrm{opt}}(\nu) = \dfrac{k_1}{\Gamma_0}\,S^*(\nu)\,e^{-2i\pi\nu t_0}`
      * - Réponse impulsionnelle
        - :math:`h_{\mathrm{opt}}(t) = \dfrac{k_1}{\Gamma_0}\,s^*(t_0 - t)`
      * - Signal filtré
        - :math:`Y(t) \approx \gamma_{Xs}(t - t_0)`
      * - SNR maximal
        - :math:`\eta_{\max} = \dfrac{E_s}{\Gamma_0}`

   La réponse impulsionnelle est le **motif retourné dans le temps** et
   conjugué : le filtre adapté calcule l'intercorrélation entre
   l'observation et le motif recherché. Le SNR maximal ne dépend que de
   l'énergie :math:`E_s` du motif, pas de sa forme.

.. figure:: ../figures/sa_filtre_adapte.png
   :width: 90%

   Détection d'un motif dans un bruit blanc par filtrage adapté. De haut en
   bas : motif émis deux fois, observation sous :math:`(\mathcal{H}_1)`,
   sortie du filtre adapté et décision par seuillage de son enveloppe.

Le filtre adapté reste efficace à des SNR d'entrée pour lesquels les
approches naïves échouent. Il suppose en revanche de connaître le motif : un
filtre adapté à un motif différent de celui réellement présent détecte mal.

Cas d'un bruit coloré
~~~~~~~~~~~~~~~~~~~~~

Si :math:`\Gamma_B(\nu) \propto 1/\nu^{\alpha}`, on décompose le filtre
adapté en une cascade de deux filtres :

1. un filtre **blanchisseur**
   :math:`H_1(\nu) = \dfrac{e^{-i\varphi(\nu)}}{\sqrt{\nu^{-\alpha}}}`, qui
   rend le bruit blanc : :math:`Y(t) = s_1(t) + B_1(t)` ;
2. le filtre adapté à :math:`s_1(t)` en présence du bruit blanc
   :math:`B_1(t)` :
   :math:`H_2(\nu) = \dfrac{k_1}{\Gamma_0}\,S_1^*(\nu)\,e^{-2i\pi\nu t_0}`.

Le gain complexe global vaut :

.. math::

   H_{\mathrm{opt}}(\nu) = \frac{k_1}{\Gamma_0}\,\frac{S^*(\nu)}{\nu^{-\alpha}}\,e^{-2i\pi\nu t_0}.

Cas général
~~~~~~~~~~~

Pour un bruit de DSP :math:`\Gamma_B(\nu)` quelconque, la même démonstration
(inégalité de Cauchy-Schwarz) conduit à :

.. math::

   H_{\mathrm{opt}}(\nu) = k_2\,\frac{S^*(\nu)}{\Gamma_B(\nu)}\,e^{-2i\pi\nu t_0}.

Le filtre adapté privilégie les fréquences où le motif est fort et le bruit
faible.

.. admonition:: Exercice 4.2

   Reprendre la démonstration du cas blanc avec un bruit de DSP
   :math:`\Gamma_B(\nu)` quelconque, en posant
   :math:`F(\nu) = \sqrt{\Gamma_B(\nu)}\,H(\nu)`.

.. admonition:: À retenir

   - La détection consiste à choisir entre deux hypothèses à partir d'un
     filtre de détection suivi d'un seuillage.
   - Le **filtre adapté** maximise le SNR en sortie. Pour un bruit blanc,
     sa réponse impulsionnelle est le motif retourné,
     :math:`h_{\mathrm{opt}}(t) \propto s^*(t_0 - t)`, et
     :math:`\eta_{\max} = E_s/\Gamma_0`.
   - Pour un bruit coloré, on blanchit d'abord le bruit, puis on applique le
     filtre adapté au motif transformé.
