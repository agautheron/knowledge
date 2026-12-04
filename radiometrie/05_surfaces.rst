5 · Interaction avec les surfaces
=================================

.. admonition:: Objectifs
   :class: objectives

   - Définir la réflectance, la transmittance et l'absorptance, et écrire
     la conservation de l'énergie.
   - Définir la BRDF et savoir l'utiliser pour calculer une luminance
     réfléchie.
   - Distinguer réflexion lambertienne, spéculaire, brillante et
     rétroréflexion.
   - Calculer la réflectance d'un dioptre avec les formules de Fresnel.
   - Comprendre le principe et l'intérêt d'une sphère intégrante.

Réflectance, transmittance, absorptance
---------------------------------------

Un flux :math:`\Phi_i` qui tombe sur un objet est en partie réfléchi
(:math:`\Phi_r`), transmis (:math:`\Phi_t`) et absorbé (:math:`\Phi_a`). On
définit les trois rapports

.. math::

   \rho = \frac{\Phi_r}{\Phi_i}, \qquad
   \tau = \frac{\Phi_t}{\Phi_i}, \qquad
   \alpha = \frac{\Phi_a}{\Phi_i}, \qquad
   \rho + \tau + \alpha = 1.

Ces grandeurs dépendent de la longueur d'onde, de la direction d'incidence
et de la polarisation. Elles disent **combien** de flux est réfléchi, mais
pas **dans quelles directions** : c'est le rôle de la BRDF.

La BRDF
-------

La **fonction de distribution de la réflectance bidirectionnelle** (BRDF,
*Bidirectional Reflectance Distribution Function*) décrit comment une
surface redistribue la lumière qu'elle reçoit d'une direction
:math:`(\theta_i, \varphi_i)` vers une direction d'observation
:math:`(\theta_r, \varphi_r)`.

.. figure:: figures/rad_brdf_geometrie.png
   :width: 55%
   :align: center

   Géométrie de la BRDF. Un faisceau de luminance :math:`L_i`, contenu dans
   l'angle solide :math:`\mathrm{d}\Omega_i`, éclaire la surface. On
   observe la luminance réfléchie :math:`\mathrm{d}L_r` dans la direction
   :math:`(\theta_r, \varphi_r)`.

Le faisceau incident produit l'éclairement :math:`\mathrm{d}E_i =
L_i\cos\theta_i\,\mathrm{d}\Omega_i`. La BRDF est le rapport entre la
luminance réfléchie et cet éclairement :

.. math::

   f_r(\theta_i, \varphi_i; \theta_r, \varphi_r)
   = \frac{\mathrm{d}L_r}{\mathrm{d}E_i}
   = \frac{\mathrm{d}L_r}{L_i\cos\theta_i\,\mathrm{d}\Omega_i}
   \qquad (\text{sr}^{-1}).

Pour une illumination quelconque, la luminance réfléchie s'obtient en
sommant les contributions de toutes les directions d'incidence :

.. math::

   L_r(\theta_r, \varphi_r) = \int_{2\pi} f_r\,L_i(\theta_i, \varphi_i)
   \cos\theta_i\,\mathrm{d}\Omega_i.

C'est l'**équation de rendu** de l'informatique graphique, et l'outil de
base pour décrire l'apparence des matériaux. La BRDF vérifie deux
propriétés physiques :

- **réciprocité de Helmholtz** : :math:`f_r(i \to r) = f_r(r \to i)` ;
  on peut échanger source et détecteur ;
- **conservation de l'énergie** : la réflectance directionnelle
  :math:`\rho(\theta_i) = \int_{2\pi} f_r\cos\theta_r\,\mathrm{d}\Omega_r`
  est inférieure ou égale à 1.

Quelques BRDF typiques
~~~~~~~~~~~~~~~~~~~~~~

.. figure:: figures/rad_brdf_types.png
   :width: 100%
   :align: center

   Lobes de luminance réfléchie pour une même direction d'incidence
   (flèche bleue). (a) Surface lambertienne : luminance identique dans
   toutes les directions (le lobe d'intensité est un cercle). (b) Miroir :
   toute la lumière repart dans la direction spéculaire. (c) Surface
   brillante : une composante diffuse et un lobe autour de la direction
   spéculaire. (d) Rétroréflecteur : la lumière repart vers la source.

**Surface lambertienne.** La BRDF est constante. En reportant
:math:`f_r = \text{cte}` dans la définition de :math:`\rho`, on trouve
:math:`\rho = \pi f_r`, d'où

.. math::

   f_r = \frac{\rho}{\pi}, \qquad L_r = \frac{\rho\,E_i}{\pi}.

C'est la relation utilisée dans l'exercice 3.3 : une feuille blanche
(:math:`\rho \approx 0{,}9`) éclairée par 1000 W/m² a une luminance
d'environ :math:`290\ \text{W}\cdot\text{m}^{-2}\cdot\text{sr}^{-1}`, **quelle que soit
la direction d'observation**. Les étalons de réflectance diffuse
(Spectralon, sulfate de baryum) en sont de très bonnes approximations.

**Miroir.** La BRDF est une distribution de Dirac centrée sur la direction
spéculaire (:math:`\theta_r = \theta_i`, :math:`\varphi_r = \varphi_i +
\pi`). La luminance réfléchie est alors :math:`L_r = R\,L_i` : un miroir
conserve la luminance, au facteur de réflexion :math:`R` près. C'est pour
cela qu'on voit le Soleil aussi éblouissant dans un miroir que directement.

**Surfaces réelles.** La plupart des matériaux combinent une composante
diffuse (lumière qui a pénétré dans le matériau, a été diffusée puis est
ressortie) et une composante spéculaire (réflexion à l'interface, étalée
par la rugosité). Les modèles de Phong, Cook-Torrance ou GGX paramètrent ce
lobe spéculaire.

Réflexion sur un dioptre : formules de Fresnel
----------------------------------------------

À l'interface entre deux milieux transparents d'indices :math:`n_1` et
:math:`n_2`, la réflectance se déduit des équations de Maxwell. Elle dépend
de la polarisation : composante perpendiculaire au plan d'incidence
(:math:`s`) ou parallèle (:math:`p`). Avec :math:`\theta_t` l'angle de
réfraction (:math:`n_1\sin\theta_i = n_2\sin\theta_t`) :

.. math::

   R_s = \left(\frac{n_1\cos\theta_i - n_2\cos\theta_t}
                    {n_1\cos\theta_i + n_2\cos\theta_t}\right)^2, \qquad
   R_p = \left(\frac{n_1\cos\theta_t - n_2\cos\theta_i}
                    {n_1\cos\theta_t + n_2\cos\theta_i}\right)^2.

En lumière non polarisée, :math:`R = (R_s + R_p)/2`. En incidence normale,
les deux coïncident :

.. math::

   R_0 = \left(\frac{n_2 - n_1}{n_2 + n_1}\right)^2.

.. figure:: figures/rad_fresnel.png
   :width: 90%
   :align: center

   Réflectance d'un dioptre air-verre (à gauche) et verre-air (à droite).
   :math:`R_p` s'annule à l'incidence de Brewster ; au-delà de l'angle
   limite (41,8° pour :math:`n = 1{,}5`), la réflexion est totale.

Retenons qu'un dioptre air-verre réfléchit environ 4 % en incidence
normale, et que cette réflexion augmente rapidement au-delà de 60°. Un
traitement antireflet multicouche la ramène sous 0,5 %.

La sphère intégrante
--------------------

Une **sphère intégrante** est une sphère creuse dont la paroi intérieure
est recouverte d'un revêtement très réfléchissant et lambertien
(:math:`\rho_w` de 0,95 à 0,99). Un flux qui y entre subit un très grand
nombre de réflexions diffuses, qui effacent toute mémoire de sa direction et
de sa répartition initiales.

.. figure:: figures/rad_sphere_integrante.png
   :width: 55%
   :align: center

   Sphère intégrante. Le flux :math:`\Phi_0` entre par un port, se réfléchit
   de nombreuses fois sur la paroi, et produit un éclairement uniforme
   :math:`E_d` sur le détecteur. Un écran (trait noir) empêche le détecteur
   de voir directement la zone éclairée en premier.

Pour une sphère idéale (sans ports) de rayon :math:`R`, l'éclairement de la
paroi après la première réflexion vaut, par un bilan sur toutes les
réflexions successives :

.. math::

   E = \frac{\Phi_0}{4\pi R^2}\,\frac{\rho_w}{1 - \rho_w}.

Le facteur :math:`\rho_w/(1-\rho_w)` est le **multiplicateur de la
sphère** : il vaut 49 pour :math:`\rho_w = 0{,}98`. La sphère sert à :

- mesurer le **flux total** d'une source (LED, lampe), quel que soit son
  diagramme d'émission ;
- mesurer la **réflectance ou la transmittance totale** (diffuse et
  spéculaire) d'un échantillon ;
- réaliser une **source de luminance uniforme**, pour étalonner une caméra
  ou mesurer la non-uniformité de ses pixels.

Exercices
---------

Exercice 5.1 · BRDF d'une surface lambertienne
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Une surface a une BRDF constante :math:`f_r`. Calculer sa réflectance
   :math:`\rho` et en déduire :math:`f_r = \rho/\pi`.
2. Cette surface est éclairée par un éclairement :math:`E` venant d'une
   seule direction. Exprimer la luminance réfléchie et l'exitance. Vérifier
   que :math:`M = \pi L_r = \rho E`.
3. Pourquoi une surface ne peut-elle pas avoir une BRDF constante
   supérieure à :math:`1/\pi\ \text{sr}^{-1}` ?

.. solution::

   1. :math:`\rho = \int_{2\pi} f_r\cos\theta_r\,\mathrm{d}\Omega_r = f_r\,
      \Omega_p = \pi f_r` (chapitre 1).
   2. :math:`L_r = f_r E = \rho E/\pi`, indépendante de la direction. La
      surface réfléchissante se comporte comme une source lambertienne,
      d'exitance :math:`M = \pi L_r = \rho E` : elle renvoie bien la
      fraction :math:`\rho` du flux reçu.
   3. On aurait :math:`\rho = \pi f_r > 1` : la surface renverrait plus
      d'énergie qu'elle n'en reçoit.

Exercice 5.2 · Pertes par réflexion
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Calculer la réflectance en incidence normale d'un dioptre air-verre
   (:math:`n = 1{,}5`).
2. En déduire la transmission d'une lame de verre non traitée (deux
   dioptres), en négligeant les réflexions multiples.
3. Un objectif comporte 12 lentilles non traitées. Quelle est sa
   transmission ? Que devient-elle si chaque dioptre est traité antireflet
   (:math:`R = 0{,}5\,\%`) ? Où part la lumière perdue ?

.. solution::

   1. :math:`R_0 = (0{,}5/2{,}5)^2 = 0{,}04`.
   2. :math:`T = (1 - 0{,}04)^2 = 0{,}92`.
   3. 24 dioptres : :math:`T = 0{,}96^{24} = 0{,}38` sans traitement, et
      :math:`0{,}995^{24} = 0{,}89` avec. La lumière réfléchie ne disparaît
      pas : elle rebondit entre les lentilles et forme un voile et des
      images fantômes qui dégradent le contraste. Les traitements
      antireflets ont rendu possibles les zooms modernes.

Exercice 5.3 · Sphère intégrante
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Une sphère de 5 cm de rayon, de réflectance :math:`\rho_w = 0{,}98`, reçoit
un faisceau laser de 10 mW.

1. Calculer l'éclairement de la paroi.
2. On démontre qu'en présence de ports d'entrée et de détection, qui
   occupent une fraction :math:`f` de la paroi et ne réfléchissent rien, le
   multiplicateur devient :math:`\rho_w/[1 - \rho_w(1 - f)]`. Calculer le
   multiplicateur pour :math:`f = 2\,\%` et commenter.
3. Le détecteur, de 1 mm² de surface, est placé dans la paroi. Quel flux
   reçoit-il (sans ports) ?

.. solution::

   1. :math:`E = \dfrac{0{,}01}{4\pi\,(0{,}05)^2} \times \dfrac{0{,}98}{0{,}02}
      = 0{,}318 \times 49 = 15{,}6\ \text{W}\cdot\text{m}^{-2}`.
   2. :math:`0{,}98/(1 - 0{,}98 \times 0{,}98) = 24{,}7` : les ports
      divisent le multiplicateur par deux. Le multiplicateur est très
      sensible à :math:`\rho_w` et à :math:`f` ; c'est pourquoi on étalonne
      toujours une sphère avec une source de référence plutôt que d'utiliser
      la formule.
   3. :math:`\Phi_d = E \times 10^{-6} = 15{,}6` µW, soit 0,16 % du flux
      entrant : la sphère uniformise la lumière au prix d'une forte
      atténuation.
