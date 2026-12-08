Partie 2 · Synthèse de filtres RII
==================================

.. admonition:: Objectifs
   :class: objectives

   - Expliquer pourquoi un filtre RII ne peut pas avoir une phase linéaire.
   - Rappeler les propriétés des filtres analogiques (fonction de transfert,
     causalité, stabilité) et leurs grandes familles.
   - Énoncer les contraintes d'une conversion analogique/numérique.
   - Synthétiser un filtre RII par la transformation bilinéaire.

Diapositives du cours : `diapositives <../slides/partie2/index.html>`__.

Introduction
------------

Un filtre à phase linéaire vérifie :math:`H(z) = z^{-N}H(z^{-1})` : il doit
contenir l'inverse de chacun de ses pôles et zéros. Un filtre RII causal et
stable a ses pôles dans le cercle unité ; leurs inverses seraient à
l'extérieur. **Un filtre RII stable ne peut donc pas avoir une phase
linéaire.**

La synthèse des RII s'appuie sur le cadre théorique du filtrage analogique :

1. on définit la fonction de transfert d'un filtre analogique qui respecte
   le gabarit ;
2. on la convertit dans le domaine discret.

Rappels sur les filtres analogiques
-----------------------------------

.. admonition:: Fonction de transfert

   Un filtre analogique est décrit par sa fonction de transfert

   .. math::

      H_a(p) = \frac{\sum_{l=0}^{M}\beta_l\, p^l}{\sum_{k=0}^{N}\alpha_k\, p^k},

   qui est la transformée de Laplace de sa réponse impulsionnelle :

   .. math::

      H_a(p) = \int_{-\infty}^{\infty} h(t)\,e^{-pt}\,\mathrm{d}t,
      \qquad p = \sigma + i\omega \in \mathbb{C},

   définie sur un domaine de convergence
   :math:`D = \{p : \sigma_1 < \Re(p) < \sigma_2\}`.

Elle correspond à l'équation différentielle à coefficients constants

.. math::

   \sum_{k=0}^{N}\alpha_k\,\frac{\mathrm{d}^k y}{\mathrm{d}t^k} = \sum_{l=0}^{M}\beta_l\,\frac{\mathrm{d}^l x}{\mathrm{d}t^l}.

- **Causalité** : le filtre est causal si le domaine de convergence est un
  demi-plan droit :math:`\Re(p) > \sigma_1`.
- **Gain complexe** : on pose :math:`p = 2i\pi\nu`. Le gain complexe, s'il
  existe, est la restriction de :math:`H_a(p)` à l'axe imaginaire, et c'est
  la TF de la RI.
- **Stabilité** : le filtre est stable si et seulement si le domaine de
  convergence contient l'axe imaginaire (la RI admet une TF). Un filtre
  causal est stable si **tous ses pôles sont à partie réelle strictement
  négative**.

Familles de filtres analogiques
-------------------------------

Chaque famille réalise un compromis différent entre l'ordre du filtre
(complexité), la largeur de la bande de transition, l'amplitude des
oscillations et l'allure de la phase en bande passante.

.. list-table::
   :header-rows: 1
   :widths: 20 45 35

   * - Famille
     - Gain
     - Caractéristiques
   * - Butterworth
     - :math:`|H(\nu)|^2 = \dfrac{1}{1 + (\nu/\nu_c)^{2N}}`
     - tout-pôles ; gain monotone, maximalement plat en bande passante
   * - Tchebychev I
     - :math:`|H(\nu)|^2 = \dfrac{1}{1 + \epsilon^2 T_N^2(\nu/\nu_p)}`
     - tout-pôles ; oscillations constantes en bande passante, gain monotone
       en bande atténuée
   * - Tchebychev II
     - :math:`|H(\nu)|^2 = \dfrac{1}{1 + \big(\epsilon^2 T_N^2(\nu_p/\nu)\big)^{-1}}`
     - pôles et zéros ; gain monotone en bande passante, oscillations
       constantes en bande atténuée
   * - Elliptique
     - :math:`|H(\nu)|^2 = \dfrac{1}{1 + \epsilon^2 U_N^2(\nu/\nu_p)}`
     - pôles et zéros ; oscillations dans les deux bandes ; transition la
       plus étroite à ordre égal
   * - Bessel
     - :math:`H(p) = \dfrac{1}{\sum_{k=0}^{N} a_k p^k}`
     - tout-pôles ; phase quasi linéaire en bande passante, transition large

:math:`T_N` est le polynôme de Tchebychev d'ordre :math:`N`
(:math:`T_N(1) = 1`), :math:`U_N` une fonction elliptique de Jacobi, et
:math:`\epsilon` règle l'amplitude des oscillations. Pour Butterworth,
:math:`|H(\nu_p)| = 1/\sqrt{1 + \epsilon^2}` ; avec :math:`\epsilon = 1`,
:math:`\nu_p = \nu_c` est la fréquence de coupure à −3 dB. Les coefficients
de Bessel valent
:math:`a_k = \dfrac{(2N-k)!}{2^{N-k}\,k!\,(N-k)!}`.

.. figure:: ../figures/sf_familles.png
   :width: 85%

   Gain de filtres passe-bas analogiques d'ordre 5 des différentes familles
   (Cauer désigne le filtre elliptique).

.. admonition:: Exercice 2.1

   À ordre égal, classer les familles selon la largeur de leur bande de
   transition. Laquelle choisir pour un signal dont il faut préserver la
   forme temporelle ?

Conversion analogique/numérique
-------------------------------

Plusieurs méthodes permettent de convertir un filtre analogique en filtre
numérique. Elles doivent **préserver le profil fréquentiel** et **conserver
la stabilité** :

- un filtre analogique causal et stable a tous ses pôles à partie réelle
  strictement négative ;
- un filtre numérique causal est stable si tous ses pôles sont dans le
  cercle unité.

.. admonition:: Principe de la conversion

   - L'**axe imaginaire** du plan de Laplace doit être envoyé sur le
     **cercle unité** du plan en :math:`z` : les gains complexes se
     correspondent.
   - Le **demi-plan gauche** doit être envoyé à l'**intérieur du cercle
     unité** : la stabilité est conservée.

Transformation bilinéaire
-------------------------

La transformation bilinéaire repose sur l'approximation d'une intégrale par
la méthode des trapèzes. Pour l'intégrateur :math:`y'(t) = x(t)`, de
fonction de transfert :math:`H_a(p) = 1/p`, on a

.. math::

   y(t) = \int_{t_0}^{t} x(\tau)\,\mathrm{d}\tau + y(t_0)
   \approx \frac{t - t_0}{2}\big(x(t) + x(t_0)\big) + y(t_0).

Entre deux échantillons distants de :math:`T`,
:math:`y[n] = \frac{T}{2}\big(x[n] + x[n-1]\big) + y[n-1]`, soit en TZ :

.. math::

   H(z) = \frac{T}{2}\,\frac{1 + z^{-1}}{1 - z^{-1}}.

En comparant à :math:`H_a(p) = 1/p` :

.. admonition:: Transformation bilinéaire

   .. math::

      p = \frac{2}{T}\,\frac{1 - z^{-1}}{1 + z^{-1}}.

Avec :math:`p = \sigma + 2i\pi\nu` et :math:`z = \rho\,e^{2i\pi f}`, on
identifie les parties réelles et imaginaires :

.. math::

   \sigma = \frac{2}{T}\,\frac{\rho^2 - 1}{\rho^2 + 1 + 2\rho\cos(2\pi f)},
   \qquad
   2\pi\nu = \frac{2}{T}\,\frac{2\rho\sin(2\pi f)}{\rho^2 + 1 + 2\rho\cos(2\pi f)}.

- :math:`\sigma < 0 \Leftrightarrow \rho < 1` : le demi-plan gauche est
  envoyé dans le disque unité, la **stabilité est conservée** ;
- :math:`\sigma = 0 \Leftrightarrow \rho = 1` : l'axe imaginaire est envoyé
  sur le cercle unité.

Sur le cercle unité, les formules de l'angle moitié donnent la
correspondance entre fréquences :

.. math::

   \nu = \frac{1}{\pi T}\tan(\pi f),
   \qquad
   f = \frac{1}{\pi}\arctan(\pi\nu T).

Cette relation est **non linéaire** (distorsion des fréquences, ou
*frequency warping*) : tout l'axe :math:`\nu \in \mathbb{R}` est comprimé
dans :math:`]-1/2, 1/2[`. Le gain numérique est donc déformé ; on choisit
:math:`T` (ou l'on pré-déforme les fréquences du gabarit) pour que les
fréquences critiques soient respectées.

.. admonition:: Exemple · Passe-bas de Butterworth

   On veut un filtre numérique qui perd au plus :math:`\delta_p = 1` dB à
   :math:`f_p = 0{,}1` et au moins :math:`\delta_a = 15` dB à
   :math:`f_a = 0{,}15`. Avec la transformation bilinéaire, le gain de
   Butterworth devient

   .. math::

      |H(f)|^2 = \frac{1}{1 + \Big(\dfrac{\tan(\pi f)}{\pi T\nu_c}\Big)^{2N}}.

   Les deux contraintes s'écrivent
   :math:`\Big(\dfrac{\tan(\pi f_p)}{\pi T\nu_c}\Big)^{2N} = 10^{\delta_p/10} - 1`
   et
   :math:`\Big(\dfrac{\tan(\pi f_a)}{\pi T\nu_c}\Big)^{2N} = 10^{\delta_a/10} - 1`.

.. admonition:: Exercice 2.2

   En divisant les deux contraintes, déterminer l'ordre :math:`N`
   minimal, puis la valeur de :math:`\pi T\nu_c` qui respecte exactement la
   contrainte en bande atténuée. Vérifier le résultat avec
   ``scipy.signal.buttord`` et ``scipy.signal.butter``.

.. figure:: ../figures/sf_bilineaire.png
   :width: 85%

   À gauche, correspondance non linéaire entre fréquence analogique et
   fréquence numérique. À droite, gain d'un passe-bas de Butterworth
   numérique obtenu par transformation bilinéaire ; les zones grisées sont
   interdites par le gabarit.

.. admonition:: À retenir · Filtres RII

   - Plus efficaces qu'un RIF à caractéristiques équivalentes (ordre plus
     faible).
   - Ils s'appuient sur des familles de filtres analogiques bien établies.
   - Pas de phase linéaire possible sur toute la bande.
   - Risque d'instabilité dû aux pôles.
   - Plus sensibles aux erreurs de quantification des coefficients.
