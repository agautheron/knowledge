Temps et fréquence
==================

En domaine temporel, on compare des **TPSF** (*temporal point spread
functions*) : la réponse à une impulsion lumineuse. En domaine
fréquentiel, on compare une **amplitude** et une **phase** à une fréquence
de modulation. MCX travaille naturellement en temps ; Redbird sait faire
les deux. Les pièges sont la **grille temporelle** de MCX, sa **durée**
et les **conventions de phase**.

Les portes temporelles de MCX
-----------------------------

MCX enregistre la fluence dans des **portes** [MCXdoc]_ définies par ``tstart``,
``tend`` et ``tstep`` :

.. math::

   N_g = \left\lceil \frac{t_{\text{end}} - t_{\text{start}}}{\Delta t}
   \right\rceil, \qquad
   G_k = \big[t_{\text{start}} + k\Delta t,\;
   t_{\text{start}} + (k+1)\Delta t\big],

où :math:`G_k` est la porte d'indice :math:`k`, compté à partir de 0.
Avec ``outputtype = 'flux'``, la valeur d'une porte est un **taux de
fluence moyen** sur la porte (mm\ :sup:`-2` s\ :sup:`-1`). Deux
conséquences :

- la valeur correspond au **centre** de la porte,
  :math:`t_k = t_{\text{start}} + (k + \tfrac12)\Delta t`, pas à son
  début : sinon la TPSF paraît en avance d'une demi-porte ;
- pour comparer à une solution ponctuelle (Redbird ou analytique), la
  porte doit être **courte devant les variations de la TPSF** : 20 à
  50 ps pour des distances de 10 à 30 mm.

Avec ``outputtype = 'fluence'``, la valeur est déjà intégrée sur la porte
(mm\ :sup:`-2`) : pas de multiplication par :math:`\Delta t`.

La troncature par ``tend``
--------------------------

MCX **arrête** chaque photon quand son temps de vol dépasse ``tend``. Ces
photons sont perdus pour la fluence **et** pour les détecteurs. Or les
photons tardifs sont ceux qui ont parcouru les plus longs chemins : ils
comptent d'autant plus que l'absorption est faible et la distance grande.

.. figure:: figures/mr_tpsf.png
   :width: 100%
   :align: center

   À gauche, TPSF de réflectance à 10 et 20 mm : Monte Carlo CPU (points)
   et diffusion (traits, [Patterson1989]_ [Kienle1997]_), normalisées par
   leur maximum. À droite, fraction
   du signal CW à 20 mm portée par les photons plus lents que
   :math:`t_{\text{end}}`, pour trois absorptions. Le trait vertical marque
   5 ns.

Une comparaison **CW** faite avec une seule porte trop courte sous-estime
donc la fluence de MCX, de plus en plus loin de la source. À 20 mm, une
fenêtre de 5 ns (valeur courante dans les exemples et les ponts entre les
codes) perd moins de :math:`10^{-5}` du signal pour :math:`\mu_a = 0.01`,
:math:`3\times 10^{-4}` pour :math:`0.005` et 0.7 % pour :math:`0.002`
mm\ :sup:`-1`. Une fenêtre de 2 ns perd 12 % à :math:`\mu_a = 0.002`.
Les pertes croissent vite avec la distance.

.. tip::

   Choisissez ``tend`` pour que la fraction perdue soit inférieure à
   :math:`10^{-3}` au détecteur le plus éloigné. La queue de la TPSF
   décroît comme :math:`t^{-5/2}e^{-\mu_a v t}` : à 20 mm, la figure
   donne 3 ns pour :math:`\mu_a = 0.01`, 4 ns pour :math:`0.005` et 8 ns
   pour :math:`0.002` mm\ :sup:`-1`. En cas de doute, doublez ``tend`` et
   vérifiez que rien ne change.

Vitesse de la lumière
---------------------

Les deux codes utilisent :math:`v = c_0/n` avec l'indice du milieu.
L'indice fixe donc la position du pic de la TPSF : une erreur de 5 % sur
:math:`n` décale le pic de 5 %. Dans un milieu hétérogène, MCX utilise
l'indice de chaque voxel (et réfracte aux interfaces) ; Redbird prend
l'indice de chaque élément dans le terme :math:`1/v`.

Pour les photons détectés, MCX ne stocke pas le temps mais les **chemins
partiels** :math:`L_j` dans chaque milieu. Le temps de vol vaut :

.. math::

   t = \sum_j \frac{n_j L_j}{c_0}.

Les fonctions ``pmcx.dettime`` et ``mcxdettime`` font ce calcul [pmcx]_. C'est
ce qui permet de recalculer une TPSF avec d'autres portes que celles de
la simulation, ou pour un autre :math:`\mu_a` (en repondérant par
:math:`e^{-\mu_a L}`).

.. warning::

   ``dettpsf`` ajoute les photons **hors de la fenêtre** demandée dans la
   première ou la dernière case : la dernière case de la TPSF n'est pas
   fiable. Prenez une fenêtre plus large que la zone d'intérêt.

Redbird en temps
----------------

Si ``cfg`` contient ``tstart``, ``tstep`` et ``tend``, ``runforward``
appelle un solveur temporel (Crank-Nicolson) [redbirdpy]_. Le résultat a la forme
:math:`N_{\text{det}} \times N_{\text{src}} \times N_t`, en mm\ :sup:`-2`
s\ :sup:`-1`, et l'impulsion est appliquée à ``tstart``. Le pas de temps
fixe la précision : avec 20 ps et des éléments de 1 mm, le pic est
reproduit à 3 ou 4 % près et son instant à un pas près.

Domaine fréquentiel
-------------------

Redbird résout directement en fréquence avec ``cfg.omega``
:math:`= 2\pi f` (rad/s). MCX n'a pas de mode fréquentiel : on obtient
l'amplitude et la phase par **transformée de Fourier** des temps de vol
des photons détectés :

.. math::

   \tilde M(\omega) = \frac{1}{N\pi r_d^2}\sum_i w_i\,e^{-i\omega t_i},

ou de la TPSF par portes (moins précis : il faut :math:`\Delta t \ll 1/f`
et ``tend`` assez long).

Les deux conventions de signe existent dans la littérature
(:math:`e^{+i\omega t}` ou :math:`e^{-i\omega t}`). Celle de Redbird
correspond à :math:`\tilde\phi(\omega) = \int \phi(t)\,e^{-i\omega t}dt`,
de sorte que le **retard de phase** est :math:`\varphi = -\arg\tilde\phi`,
positif et croissant avec la distance. Le moyen le plus sûr de le
vérifier : calculer la transformée de Fourier de la TPSF de Redbird et la
comparer à sa solution fréquentielle. Sur la grille du script
``compare_temporel``, les deux coïncident à :math:`10^{-3}` près en
amplitude et à 0.01° près en phase.

.. figure:: figures/mr_fd.png
   :width: 100%
   :align: center

   À 100 MHz : à gauche, amplitude (:math:`\ln \rho^2|\tilde\phi|`, droite
   en diffusion) ; à droite, retard de phase, Monte Carlo (réflectance par
   transformée de Fourier des temps de vol) et Redbird (fluence à
   :math:`\ell_{tr}`, domaine 50 × 50 × 25). Les amplitudes sont
   ramenées à zéro à 5 mm. Les phases coïncident à 0.4° près ; les pentes
   d'amplitude diffèrent de 5 % (réflectance contre fluence, domaine
   fini).

Comparez donc :

- les **pentes** :math:`d\ln(\rho^2 |\tilde M|)/d\rho` et :math:`d\varphi/d\rho`,
  qui ne dépendent que des propriétés optiques ;
- les **différences** de phase entre détecteurs, plutôt que la phase
  absolue, qui dépend du point de lecture (fluence ou réflectance,
  profondeur) et de la modélisation de la source. Ici l'écart de phase
  absolue est faible (0.4° au plus), mais il peut atteindre quelques
  degrés près de la source ou à haute fréquence.

Exercices
---------

Exercice 3.1 · Une demi-porte
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Avec ``tstep = 100`` ps, la TPSF de MCX semble en avance de 50 ps sur
celle de Redbird. Pourquoi ?

.. solution::

   Le temps associé à la porte :math:`k` a été pris au début de la porte,
   :math:`t_{\text{start}} + k\Delta t`, au lieu de son centre
   :math:`t_{\text{start}} + (k + 1/2)\Delta t`. La différence vaut une
   demi-porte : 50 ps.

Exercice 3.2 · Faible absorption
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Avec :math:`\mu_a = 0.002` mm\ :sup:`-1`, :math:`n = 1.37`, la fluence CW
de MCX (une porte de 2 ns) est 12 % plus faible que celle de Redbird à
20 mm, et l'écart est presque nul à 5 mm. Proposer une explication et un test.

.. solution::

   Les photons plus lents que 2 ns sont perdus ; à 20 mm et faible
   absorption, ils portent une part importante du signal (12 % d'après la
   figure de troncature). Près de la source, les chemins sont courts et
   rien n'est perdu. Test : refaire la simulation avec ``tend = 10`` ns ;
   l'écart doit tomber sous 0.1 %. Ordre de grandeur : :math:`v = 0.219`
   mm/ps et :math:`1/(\mu_a v) = 2.3` ns, du même ordre que la fenêtre.

Exercice 3.3 · Le signe de la phase
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

On calcule la phase de MCX par
``np.angle(np.sum(wgt * np.exp(-1j * w * t)))`` et l'on obtient des valeurs
négatives qui décroissent avec la distance, alors que Redbird donne des
valeurs positives et croissantes. Que faire ?

.. solution::

   Rien n'est faux, il manque un signe. Avec :math:`e^{-i\omega t}`, la
   somme a un argument voisin de :math:`-\omega\langle t\rangle`, négatif.
   Le **retard** de phase est :math:`\varphi = -\arg\tilde M`, positif et
   croissant avec la distance : c'est la grandeur que l'on compare à
   ``-np.angle(detval)`` de Redbird. Fixez une fois pour toutes la
   convention (transformée en :math:`e^{-i\omega t}`, retard
   :math:`-\arg`) et vérifiez-la sur la transformée de Fourier de la TPSF
   de Redbird.
