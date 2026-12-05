Mesures aux détecteurs
======================

« La valeur au détecteur » n'a pas le même sens dans les deux codes. MCX
compte les photons qui **sortent** du milieu dans un disque ; Redbird lit
la **fluence** en un point situé **sous** la surface. Ce chapitre fait le
lien entre les deux.

Trois façons de lire un détecteur
---------------------------------

.. figure:: figures/mr_detecteurs.png
   :width: 100%
   :align: center

   Trois lectures d'un même détecteur. En (a), fluence moyenne dans
   quelques voxels de MCX sous le détecteur. En (b), photons détectés de
   MCX : réflectance diffuse, poids des photons sortis dans le disque de
   rayon :math:`r_d`, divisé par l'aire et le nombre de photons lancés.
   En (c), valeur de Redbird : fluence au point enfoncé de
   :math:`\ell_{tr}` sous le détecteur.

.. list-table::
   :header-rows: 1
   :widths: 22 28 25 25

   * - Lecture
     - Grandeur
     - Unité (source unité)
     - Comment l'obtenir
   * - (a) volume MCX
     - fluence :math:`\phi` moyenne dans des voxels
     - mm\ :sup:`-2`
     - ``flux`` × ``tstep``, sommé sur les portes
   * - (b) photons détectés MCX
     - réflectance :math:`R` (flux sortant)
     - mm\ :sup:`-2`
     - ``pmcx.cwdref`` / ``mcxcwdref`` [Yao2018]_
   * - (c) Redbird
     - fluence :math:`\phi(\mathbf r_d + \ell_{tr}\hat{\mathbf n})`
     - mm\ :sup:`-2`
     - ``detval`` de ``runforward``

Les trois ont la même unité, mais ce ne sont pas les mêmes grandeurs :
la fluence et la réflectance diffèrent d'un facteur de l'ordre de
:math:`2A \approx 5.5` pour :math:`n = 1.37`. Une comparaison de (b) avec
(c) sans conversion est fausse d'un facteur 8 à 9 ; une comparaison de
(a) avec (c) l'est de 10 à 30 % parce que les profondeurs diffèrent.

Fluence et réflectance en diffusion
-----------------------------------

En diffusion, le flux qui sort par la surface est :math:`J = -D\,
\partial\phi/\partial z` (vers l'extérieur). La condition de Robin le relie
à la fluence au bord [Haskell1994]_ :

.. math::

   J(\rho) = \frac{\phi(\rho, 0)}{2A}.

C'est la formule à utiliser pour **Redbird** : on lit la fluence aux
**nœuds de surface** (pas ``detval``) et on divise par :math:`2A`. La
formule analytique de Kienle et Patterson [Kienle1997]_ (``semi_infinite_cw_flux``)
calcule la même grandeur dans un milieu semi-infini ; elle combine
dérivée normale et fluence à :math:`z = 0`.

.. figure:: figures/mr_reflectance.png
   :width: 100%
   :align: center

   À gauche, réflectance Monte Carlo (points, CPU) et formule de Kienle
   (traits) pour trois absorptions. À droite, rapport des deux, et rapport
   à :math:`\phi(0)/(2A)` (carrés, :math:`\mu_a = 0.01`). Au-delà de 4 mm,
   le Monte Carlo s'accorde avec Kienle à 3 à 8 % près ; près de la
   source, la diffusion est en défaut.

Les deux estimateurs de diffusion ne sont pas équivalents :
:math:`\phi(0)/(2A)` surestime la réflectance près de la source (de 25 %
à 3 mm, 10 % à 10 mm) et ne rejoint le Monte Carlo qu'au-delà de 20 mm. La
formule de Kienle, qui combine fluence et flux avec des coefficients tirés
des équations de Fresnel, est plus proche du Monte Carlo. Ces écarts sont
**du modèle**, pas des codes : ne cherchez pas à les corriger, mais
choisissez le même estimateur quand vous comparez deux calculs de
diffusion.

.. tip::

   Pour comparer Redbird à MCX par **les photons détectés**, calculez
   :math:`\phi(z{=}0)/(2A)` dans Redbird. Pour comparer par **la
   fluence volumique**, utilisez ``detval`` (à :math:`\ell_{tr}`) et la
   fluence MCX **interpolée à la même profondeur**, ou la moyenne des
   nœuds dans les voxels de MCX (chapitre 1).

Rayon du détecteur
------------------

Plus le disque de MCX est grand, plus il capte de photons : le bruit
diminue comme :math:`1/r_d`. Mais la réflectance n'est pas constante sur
le disque. Pour une fonction régulière, la moyenne sur un disque vaut :

.. math::

   \langle R\rangle_{r_d} \approx R(\rho) + \frac{r_d^2}{8}\,
   \nabla^2 R(\rho),

et comme :math:`R` est convexe (décroissance quasi exponentielle), la
moyenne est **toujours trop grande**. Pour :math:`\mu_a = 0.01`,
:math:`\mu_s' = 1` mm\ :sup:`-1`, :math:`n = 1.37` :

.. list-table:: Rapport :math:`\langle R\rangle_{r_d}/R(\rho)`
   :header-rows: 1
   :widths: 25 18 18 18 18

   * - :math:`\rho` (mm)
     - :math:`r_d = 0.5`
     - :math:`r_d = 1`
     - :math:`r_d = 2`
     - :math:`r_d = 3`
   * - 5
     - 1.006
     - 1.025
     - 1.108
     - 1.286
   * - 10
     - 1.004
     - 1.014
     - 1.058
     - 1.134
   * - 20
     - 1.002
     - 1.009
     - 1.035
     - 1.079

Avec :math:`r_d = 1` mm, le biais reste sous 3 %. Au-delà, comparez
Redbird **moyenné sur le même disque** (moyenne des nœuds de surface dans
le disque, ou formule ci-dessus), pas sa valeur au centre.

.. note::

   Dans MCX, un photon est compté par un détecteur s'il sort du domaine à
   moins de :math:`r_d` du centre ``detpos``. Le détecteur doit donc être
   **sur** la surface (``detpos`` en :math:`z = 0` avec ``issrcfrom0 =
   1``) ; un détecteur à l'intérieur ne capte que les photons sortis par
   une face voisine.

Moyenner des voxels
-------------------

Lire la fluence de MCX dans **un seul voxel** sous le détecteur est
possible, mais le voxel de surface est centré à :math:`z = 0.5` mm (avec
des voxels de 1 mm), alors que ``detval`` est à :math:`z = \ell_{tr}
\approx 1` mm. Près de la surface, :math:`\phi` **augmente** avec la
profondeur (de 30 % environ entre :math:`z = 0` et :math:`z = 1` mm) : le
voxel de surface donne 10 à 15 % de moins que ``detval``.

Les ponts entre les deux codes (Redbird appelle MCX lorsque ``cfg`` contient
un volume ``vol`` au lieu d'un maillage) lisent la fluence de MCX par une
**moyenne sur un petit cube de voxels** autour du détecteur (paramètre
``avgsize``, voir ``rbvoxelmean`` [Redbird]_). C'est robuste au bruit, mais :

- la moyenne mélange plusieurs profondeurs et plusieurs distances ; elle
  n'est pas égale à la fluence au point ;
- sur la face du domaine, les voxels du cube qui tombent à l'extérieur
  ne doivent pas compter.

Pour une **comparaison quantitative**, appliquez exactement la même
moyenne à la solution de Redbird (moyenne des nœuds, puis des voxels du
cube), plutôt que d'espérer que les deux lectures coïncident.

Exercices
---------

Exercice 4.1 · Un facteur 9
~~~~~~~~~~~~~~~~~~~~~~~~~~~

On compare ``cwdref`` de MCX à ``detval`` de Redbird et l'on trouve un
rapport voisin de 0.11, presque constant avec :math:`\rho`. D'où vient-il ?

.. solution::

   ``cwdref`` est une réflectance (flux sortant), ``detval`` une fluence à
   :math:`\ell_{tr}`. Loin de la source, :math:`R \approx \phi(0)/(2A)`
   et, d'après la solution semi-infinie, :math:`\phi(0)/\phi(\ell_{tr})
   \approx 0.7` pour :math:`\rho` de 10 à 20 mm (la fluence croît sur le
   premier millimètre). Le rapport vaut donc :math:`0.7/(2A) = 0.7/5.5
   \approx 0.13`, et la formule de Kienle donne 0.11 à 0.12 : c'est bien
   l'écart observé. Il faut comparer des grandeurs identiques
   (:math:`\phi(z{=}0)/(2A)` dans Redbird).

Exercice 4.2 · Choisir le rayon
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

On veut une réflectance MCX à :math:`\rho = 10` mm avec une incertitude
statistique de 1 % et un biais de taille inférieur à 1 %. Avec
:math:`r_d = 1` mm, :math:`10^8` photons donnent 2 % d'incertitude.
Quel rayon et combien de photons ?

.. solution::

   Le tableau donne un biais de 1.4 % pour :math:`r_d = 1` mm : il faut
   :math:`r_d \approx 0.8` mm (le biais varie comme :math:`r_d^2`, soit
   :math:`1.4\,\% \times 0.64 = 0.9\,\%`). Le nombre de photons détectés
   varie comme :math:`r_d^2` et l'incertitude comme
   :math:`1/(r_d\sqrt{N})` : pour passer de 2 % à 1 % en réduisant
   :math:`r_d` de 1 à 0.8 mm, il faut :math:`N = 10^8 \times 4 / 0.64
   \approx 6\times 10^8` photons. On peut aussi garder :math:`r_d = 2` mm
   et corriger le biais en moyennant Redbird sur le même disque.
