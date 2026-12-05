Jacobiens
=========

Le jacobien (ou matrice de sensibilité) dit de combien varie une mesure
quand on change l'absorption en un point. C'est l'objet central de la
reconstruction en tomographie optique diffuse. Les comparer entre MCX et
Redbird pose trois questions : **quelle grandeur** (dérivée de :math:`M` ou
de :math:`\ln M`), **quelle discrétisation** (nœud, élément ou voxel) et
**quel ordre** des paires source-détecteur.

Ce que l'on dérive
------------------

Pour une perturbation :math:`\delta\mu_a(\mathbf r)`, au premier ordre :

.. math::

   \delta M = \int J(\mathbf r)\,\delta\mu_a(\mathbf r)\,d^3r
   \qquad\text{(Born)}, \qquad
   \delta \ln M = \int \frac{J(\mathbf r)}{M}\,\delta\mu_a(\mathbf r)\,d^3r
   \qquad\text{(Rytov)}.

En diffusion, la méthode adjointe donne [Arridge1995]_ [Arridge1999]_ :

.. math::

   J(\mathbf r) = -\phi_s(\mathbf r)\,\phi_d(\mathbf r),

où :math:`\phi_s` est la fluence créée par la source et :math:`\phi_d`
celle créée par une source placée au détecteur (réciprocité). En Monte
Carlo, la même dérivée s'écrit avec les **chemins partiels** des photons
détectés. Pour un photon :math:`i` de poids :math:`w_i = \exp(-\sum_j
\mu_{a,j} L_{ij})`, :math:`L_{ij}` étant la longueur parcourue dans le
voxel :math:`j` [Hiraoka1993]_ :

.. math::

   \frac{\partial \ln M}{\partial \mu_{a,j}}
   = -\frac{\sum_i w_i L_{ij}}{\sum_i w_i}.

**Les deux sont négatifs** : augmenter l'absorption diminue le signal.
Certains codes ou certaines figures affichent :math:`-J` ou
:math:`|J|` ; vérifiez le signe avant de comparer.

La règle de somme
-----------------

Si l'on augmente :math:`\mu_a` **partout** de :math:`\delta\mu_a`, la
somme sur les voxels de l'expression précédente donne :

.. math::

   \sum_j \frac{\partial \ln M}{\partial \mu_{a,j}}
   = \frac{d\ln M}{d\mu_a}
   = -\frac{\sum_i w_i L_i}{\sum_i w_i} = -\langle L\rangle,

le **chemin moyen** des photons détectés. C'est le test le plus utile de
ce chapitre : il vérifie d'un coup le signe, la normalisation par
:math:`M` et le facteur de volume.

- Côté **Redbird** : :math:`\sum_k J_k/M` doit égaler la différence
  finie :math:`[\ln M(\mu_a(1+\epsilon)) - \ln M(\mu_a)]/(\epsilon\mu_a)`.
- Côté **MCX** : :math:`\langle L\rangle` se calcule directement sur les
  photons détectés (``detp.ppath``, ou ``pmcx.meanpath``).
- Entre les deux : :math:`\langle L\rangle_{\text{MCX}}` doit être proche
  de :math:`-\sum_k J_k/M` de Redbird, avec l'écart du modèle de diffusion
  (quelques pour cent loin de la source).

Sur la configuration du script ``compare_jacobien`` (grille 40 × 40 × 20,
:math:`\mu_a = 0.01`, :math:`\mu_s' = 1` mm\ :sup:`-1`), Redbird donne :

.. list-table::
   :header-rows: 1
   :widths: 40 30 30

   * - Paire (distance)
     - :math:`-\sum_k J_k/M` (mm)
     - différence finie, :math:`\epsilon = 1\,\%` (mm)
   * - 10 mm
     - 60.5
     - 61.5
   * - 15 mm
     - 97.9
     - 99.4

L'écart de 1.5 % vient de la différence finie elle-même (:math:`\ln M` n'est
pas linéaire en :math:`\mu_a`) : il diminue avec :math:`\epsilon`.

Pour la configuration des figures (une source, un détecteur à 15 mm,
grille 50 × 50 × 25), Redbird donne :math:`-\sum_k J_k/M = 98.7` mm et le
Monte Carlo CPU :math:`\langle L\rangle = 98.4` mm : 0.3 % d'écart.

.. tip::

   Le chemin moyen est aussi le **facteur de chemin différentiel** (DPF)
   [Delpy1988]_ multiplié par :math:`\rho` : :math:`\langle L\rangle \approx 6` × 10 mm
   ici. Si vous trouvez :math:`\langle L\rangle \approx \rho`, vous avez
   oublié la diffusion dans MCX (voir le chapitre 1).

Nœuds, éléments et voxels
-------------------------

.. list-table::
   :header-rows: 1
   :widths: 25 40 35

   * - Objet
     - Sens d'un coefficient
     - Pour obtenir une densité (mm\ :sup:`-3`)
   * - Redbird, nodal
     - :math:`\int J\,\psi_k\,dV` (fonction chapeau :math:`\psi_k` du nœud)
     - diviser par ``nvol`` (volume de support du nœud)
   * - Redbird, élémentaire
     - :math:`\int_{e} J\,dV`
     - diviser par ``evol``
   * - MCX (rejeu)
     - somme sur le voxel
     - diviser par le volume du voxel (:math:`\text{unitinmm}^3`)

Les trois sont des **intégrales** sur une cellule : leurs sommes sont
égales (c'est la règle de somme), mais leurs valeurs ponctuelles dépendent
de la taille des cellules. On compare donc des **densités**, puis on
ramène Redbird sur la grille de MCX par la moyenne des huit coins
(chapitre 1).

.. figure:: figures/mr_jacobien.png
   :width: 100%
   :align: center

   Densité de sensibilité :math:`-\partial\ln M/\partial\mu_a` dans le plan
   qui contient la source (:math:`x = 0`) et le détecteur (:math:`x = 15`
   mm). À gauche, Monte Carlo CPU (photons sortis dans un anneau, ramenés
   dans le plan) ; au centre, Redbird ; à droite, profil en profondeur à
   mi-distance. La « banane » a la même forme ; les deux codes diffèrent
   près de la source et du détecteur, où la diffusion n'est pas valable.

Rejeu ou méthode adjointe dans MCX
----------------------------------

MCX propose deux façons de calculer un jacobien :

**Rejeu des photons détectés** (``replay``) [Yao2018]_. On lance une première
simulation en enregistrant les germes aléatoires des photons détectés
(``issaveseed = 1``, ``savedetflag`` contenant ``'p'``), puis on relance
**les mêmes photons** avec ``cfg.seed`` égal à ces germes et un
``outputtype`` de rejeu :

- ``'jacobian'`` : jacobien en absorption ;
- ``'wl'`` : poids × chemin partiel par voxel (le numérateur de la formule
  de Monte Carlo ci-dessus) ;
- ``'wp'`` : poids × nombre de diffusions (jacobien en diffusion).

``replaydet`` choisit le détecteur (0 : tous ensemble). Il faut **une
simulation par source**, et un rejeu par détecteur.

**Méthode adjointe** (``outputtype = 'adjoint'``, versions récentes). MCX
lance aussi des photons depuis les détecteurs et forme le produit des
fluences, comme Redbird. Le résultat contient une colonne par paire
source-détecteur.

.. warning::

   La normalisation absolue des sorties de rejeu dépend de la version et
   de ``isnormalized``. La méthode sûre : calculer :math:`\langle L\rangle`
   sur les photons détectés, puis normaliser la carte ``'wl'`` pour que sa
   somme vaille :math:`-\langle L\rangle`. On compare alors **la forme**
   du jacobien à celle de Redbird, et :math:`\langle L\rangle` à la règle
   de somme de Redbird séparément. C'est ce que font les scripts.

Ordre des paires
----------------

.. figure:: figures/mr_ordre.png
   :width: 80%
   :align: center

   Deux sources et trois détecteurs. MCX range les colonnes du jacobien
   adjoint avec le détecteur le plus rapide (:math:`sN_d + d`, indices à
   partir de 0) ; redbirdpy range les lignes de son jacobien avec la
   source la plus rapide (:math:`dN_s + s`).

L'ordre des paires est **un piège** : il n'est pas le même d'un code à
l'autre, ni même entre les deux versions de Redbird. Sur les versions
utilisées pour ces notes :

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Code
     - Ordre des paires
   * - MCX (adjoint, rejeu dans une boucle source puis détecteur)
     - détecteur le plus rapide : :math:`s N_d + d`
   * - redbirdpy 0.6 (lignes de ``jac``, ``sd``)
     - source la plus rapide : :math:`d N_s + s`
   * - Redbird MATLAB (lignes de ``rbjac``, ``sd``)
     - détecteur le plus rapide : :math:`s N_d + d`

La règle : **lire l'ordre dans** ``sd``. Chaque ligne de ``sd`` donne la
source, la colonne du détecteur dans ``phi`` (décalée de :math:`N_s`) et
un indicateur d'activité ; les lignes de ``jac`` suivent ``sd``. Dans
redbirdpy, les indices de ``sd`` commencent à 0 ; dans MATLAB, à 1.

.. code-block:: python

   SD = np.asarray(sd)[:, :2].astype(int)          # redbirdpy, indices à partir de 0
   paires = [(s, dcol - NS) for s, dcol in SD]
   ordre = [s * ND + d for s, d in paires]          # indice MCX de chaque ligne Redbird
   J_mcx = J_mcx[ordre]

Un mauvais ordre ne se voit pas sur une source et un détecteur : testez
toujours avec **au moins deux sources et deux détecteurs à des distances
différentes**.

Exercices
---------

Exercice 5.1 · Un jacobien positif
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La carte MCX est positive, celle de Redbird négative, et leurs formes
coïncident. Faut-il s'inquiéter ?

.. solution::

   Non : MCX (ou le script qui l'a normalisée) affiche :math:`-J` ou un
   numérateur de la forme :math:`\sum w_i L_{ij}`, toujours positif. La
   dérivée physique est négative. Vérifiez sur la règle de somme : la
   somme doit valoir :math:`-\langle L\rangle`.

Exercice 5.2 · Trouver l'ordre
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Avec deux sources et trois détecteurs, la règle de somme de Redbird donne
:math:`-\sum J/M = (60.5, 70.6, 97.9, 105.0, 70.6, 93.6)` mm, et celle de
MCX :math:`\langle L\rangle = (61, 99, 71, 71, 106, 95)` mm environ.
Retrouver la permutation.

.. solution::

   Les chemins moyens croissent avec la distance : on apparie les valeurs
   les plus proches. MCX (détecteur le plus rapide) : (s1d1, s1d2, s1d3,
   s2d1, s2d2, s2d3). Redbird : 60.5 ↔ 61 (s1d1), 70.6 ↔ 71 (s2d1), 97.9
   ↔ 99 (s1d2), 105.0 ↔ 106 (s2d2), 70.6 ↔ 71 (s1d3), 93.6 ↔ 95 (s2d3).
   Redbird suit donc l'ordre s1d1, s2d1, s1d2, s2d2, s1d3, s2d3 : la
   source est la plus rapide, comme dans redbirdpy. L'égalité 70.6 / 70.6
   (deux paires symétriques à la même distance) montre pourquoi il faut
   des distances toutes différentes pour un test sans ambiguïté.
