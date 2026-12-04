Chapitre III · Optique physique (3) : diffraction
=================================================

.. admonition:: Objectifs
   :class: objectives

   - Énoncer le principe de Huygens-Fresnel et l'utiliser pour calculer une
     figure de diffraction.
   - Calculer la figure de diffraction à l'infini d'une fente et d'une
     ouverture rectangulaire.
   - Interpréter la figure diffracto-interférentielle des fentes d'Young.
   - Appliquer le critère de Rayleigh et calculer la limite de résolution
     d'un microscope à partir de son ouverture numérique.

Le phénomène de diffraction
---------------------------

On éclaire une ouverture par une source ponctuelle et on observe la lumière
transmise sur un écran. Quand l'ouverture devient petite (une fraction de
millimètre), on n'obtient pas une tache nette (projection géométrique) mais
une figure étalée, avec des anneaux ou des franges : c'est la
**diffraction**. Elle se manifeste dès que l'obstacle a une taille comparable
à la longueur d'onde, et s'interprète comme l'interférence des ondes
diffusées par tous les points de l'ouverture.

Principe de Huygens-Fresnel
---------------------------

La lumière se propage de proche en proche. Chaque point d'une surface
d'onde :math:`\Sigma_1` atteinte à l'instant :math:`t_1` se comporte comme
une **source secondaire** qui émet une ondelette sphérique. À l'instant
:math:`t_2 = t_1 + \mathrm{d}t`, l'enveloppe de ces ondelettes est la
nouvelle surface d'onde :math:`\Sigma_2` (Huygens). Fresnel ajoute que les
sources secondaires sont **cohérentes** : l'amplitude en un point est la
somme des amplitudes des ondelettes, qui **interfèrent**.

Diffraction à l'infini par une fente
------------------------------------

Une fente de largeur :math:`a` est éclairée sous incidence normale par une
onde plane ; on observe dans le plan focal d'une lentille de focale
:math:`f` (diffraction à l'infini). La source secondaire située à
:math:`y` du centre de la fente émet dans la direction :math:`\theta` avec
un déphasage :math:`2\pi y\sin\theta/\lambda` par rapport au centre. En
sommant sur toute la fente :

.. math::

   \underline{E}(\theta) \propto \int_{-a/2}^{a/2}
   e^{-2i\pi y\sin\theta/\lambda}\,\mathrm{d}y
   \quad\Longrightarrow\quad
   I(\theta) = I_0\,\frac{\sin^2 u}{u^2}, \qquad
   u = \frac{\pi a\sin\theta}{\lambda}.

- La **frange centrale** est deux fois plus large que les franges
  latérales ; ses bords sont les premiers zéros,
  :math:`\sin\theta = \pm\lambda/a`.
- Dans le plan focal, aux petits angles, sa largeur est

  .. math::

     \Delta x = \frac{2f\lambda}{a}.

- L'intensité des franges latérales décroît rapidement.

Plus la fente est étroite, plus la figure est étalée.

Figure diffracto-interférentielle
---------------------------------

Dans l'expérience des fentes d'Young, chaque fente (largeur :math:`a`, pas
:math:`d`) diffracte : les deux ondes qui interfèrent sont des ondes
diffractées. L'intensité est le produit d'un **facteur de diffraction**
(une fente) et d'un **facteur d'interférence** (deux fentes) :

.. math::

   I(\theta) = 4I_0 \,\frac{\sin^2 u}{u^2}\,
   \cos^2\left(\frac{\pi d\sin\theta}{\lambda}\right).

Les franges d'interférence sont modulées par l'enveloppe de diffraction ;
les franges qui tombent sur un zéro de l'enveloppe disparaissent (pour
:math:`d/a = 4`, les franges d'ordre 4, 8, …). Plus généralement, pour
:math:`N` fentes, le facteur d'interférence est celui du
:doc:`partie sur les interférences <04_interferences>`.

.. figure:: ../figures/dmo_diffraction.png
   :width: 90%

   Diffraction par une fente (gauche) et figure diffracto-interférentielle
   de deux fentes avec :math:`d/a = 4` (droite) ; en tirets, l'enveloppe de
   diffraction.

**Ouverture rectangulaire** :math:`a \times b` : la figure est le produit des
figures des deux fentes ; elle est plus étalée dans la direction la plus
étroite (largeurs de tache centrale :math:`2f\lambda/a` et
:math:`2f\lambda/b`).

**Ouverture circulaire** de diamètre :math:`D` : on obtient la **tache
d'Airy**, un disque central entouré d'anneaux. Le premier anneau sombre est
à

.. math::

   \sin\theta = 1{,}22\,\frac{\lambda}{D}.

Le facteur 1,22 vient du premier zéro de la fonction de Bessel d'ordre 1.

Pouvoir de résolution
---------------------

Tout instrument (œil, télescope, microscope) comporte des ouvertures qui
diffractent : l'image d'un point n'est pas un point mais une tache d'Airy.
Deux sources ponctuelles incohérentes ne sont séparées que si leurs taches
ne se chevauchent pas trop.

**Critère de Rayleigh** : deux images sont tout juste séparées lorsque le
maximum central de l'une coïncide avec le premier minimum de l'autre. La
séparation angulaire critique est

.. math::

   \theta_c = 1{,}22\,\frac{\lambda}{D}.

.. figure:: ../figures/dmo_rayleigh.png
   :width: 100%

   Profil d'intensité de deux taches d'Airy (en couleur) et de leur somme
   (en noir) : sources séparées, à la limite de Rayleigh, et non
   résolues.

**Exemple : l'œil.** Pour une pupille de 2,0 mm et :math:`\lambda = 500`
nm, :math:`\theta_c = 3{,}05 \times 10^{-4}` rad, soit environ une minute
d'arc : la diffraction par la pupille explique l'ordre de grandeur du
pouvoir séparateur de l'œil (:doc:`02_optique_geometrique`).

Application à la microscopie
----------------------------

Dans un microscope, l'objet est presque au foyer de l'objectif. La
résolution angulaire se convertit en résolution spatiale en multipliant par
la focale :math:`f_{\text{obj}}`. Si l'objet est dans un milieu d'indice
:math:`n`, la longueur d'onde y vaut :math:`\lambda/n`. Avec l'**ouverture
numérique**

.. math::

   \mathrm{NA} = n\sin\theta \approx \frac{nD}{2f_{\text{obj}}},

le critère de Rayleigh donne la plus petite distance résolue :

.. math::

   \Delta l = 0{,}61\,\frac{\lambda}{\mathrm{NA}}.

Exemple : :math:`\lambda = 400` nm, NA = 1,1 donne
:math:`\Delta l \approx 220` nm.

**Microscope à immersion** : en plongeant l'objet et la face avant de
l'objectif dans une huile d'indice :math:`n \approx 1{,}5`, on réduit la
longueur d'onde à :math:`\lambda/n` et on augmente l'ouverture numérique
au-delà de 1 (un objectif sec est limité à NA ≈ 0,95). Exemple :
:math:`\lambda = 400` nm, NA = 1,32 donne :math:`\Delta l \approx 185` nm.

La résolution d'un microscope optique classique est ainsi limitée à environ
:math:`\lambda/2`, soit 200 nm dans le visible.
