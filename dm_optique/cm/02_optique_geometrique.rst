Chapitre II · Optique géométrique
=================================

.. admonition:: Objectifs
   :class: objectives

   - Énoncer les principes de l'optique géométrique et ses limites.
   - Appliquer les lois de Descartes, déterminer un angle limite et prévoir
     une réflexion totale (fibres optiques).
   - Calculer la déviation par un prisme et expliquer la dispersion.
   - Construire l'image d'un objet par une lentille mince et utiliser les
     relations de conjugaison et de grandissement.
   - Calculer les grandeurs caractéristiques de l'œil, de la loupe et du
     microscope.

Préambule
---------

L'optique géométrique est une **approximation** valable lorsque les
obstacles sont grands devant la longueur d'onde (:math:`a \gg \lambda`).
Elle repose sur la notion de **rayon lumineux**, qui n'a pas d'existence
physique : seules les surfaces d'onde en ont une.

**Principe de Huygens** : tout point d'un front d'onde sert de source à des
ondelettes sphériques secondaires ; le front d'onde à l'instant
:math:`t + \mathrm{d}t` est l'enveloppe de ces ondelettes, qui ont avancé de
:math:`v\,\mathrm{d}t`. Les rayons sont perpendiculaires aux fronts d'onde.

Un objet éclairé peut arrêter la lumière (objet opaque), la diffuser
(brouillard), l'absorber (filtre) ou en émettre (luminescence). Une source à
l'infini donne des rayons parallèles ; une source à distance finie, non
collimatée, des rayons divergents.

Les trois principes
~~~~~~~~~~~~~~~~~~~

1. **Propagation rectiligne** dans un milieu homogène (indice :math:`n`
   constant).
2. **Indépendance des rayons** : des rayons qui se croisent ne se
   perturbent pas.
3. **Retour inverse** : le trajet de B vers A est le même que de A vers B.

Lois de Descartes
-----------------

À l'interface entre deux milieux homogènes d'indices :math:`n_1` et
:math:`n_2` (:math:`n = c/v \ge 1`, fonction de :math:`\lambda`), un rayon
incident donne un rayon réfléchi et un rayon réfracté. Les angles sont
mesurés **par rapport à la normale** à l'interface.

1. Le rayon réfléchi et le rayon réfracté sont dans le **plan
   d'incidence** (plan contenant le rayon incident et la normale).
2. **Réflexion** : l'angle de réflexion est égal à l'angle d'incidence,
   :math:`i' = i_1` (au signe près). Une surface polie donne une réflexion
   **spéculaire**, une surface rugueuse une réflexion **diffuse**.
3. **Réfraction** :

   .. math::

      n_1 \sin i_1 = n_2 \sin i_2.

   Aux petits angles (en radians), :math:`n_1 i_1 \approx n_2 i_2`.

La loi de la réfraction découle du **principe de Fermat** : la lumière suit
un trajet dont la durée de parcours est extrémale. C'est le problème du
maître-nageur qui court sur la plage puis nage pour rejoindre un ballon :
le trajet le plus rapide n'est pas la ligne droite.

Les différents cas de réfraction
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- :math:`n_1 = n_2` : pas de déviation. C'est le principe des **objectifs à
  immersion** en microscopie (l'huile a le même indice que la lamelle).
- :math:`n_2 > n_1` (milieu plus réfringent) : le rayon se rapproche de la
  normale, il y a **toujours** un rayon réfracté. En incidence rasante
  (:math:`i_1 = 90^\circ`), :math:`i_2` atteint l'angle limite de réfraction
  :math:`\arcsin(n_1/n_2)`.
- :math:`n_2 < n_1` (milieu moins réfringent) : le rayon s'écarte de la
  normale. Au-delà de l'**angle limite**

  .. math::

     \sin i_\ell = \frac{n_2}{n_1},

  il n'y a plus de rayon réfracté : c'est la **réflexion totale**. Pour
  l'eau dans l'air, :math:`i_\ell = 48{,}8^\circ`.

.. figure:: ../figures/dmo_refraction.png
   :width: 70%

   Angle de réfraction en fonction de l'angle d'incidence. Vers un milieu
   plus réfringent (bleu), il existe toujours un rayon réfracté ; vers un
   milieu moins réfringent (orange), la réflexion est totale au-delà de
   l'angle limite.

Fibres optiques
~~~~~~~~~~~~~~~

Une fibre est formée d'un **cœur** d'indice :math:`n_1` entouré d'une
**gaine** d'indice :math:`n_2 < n_1`. La lumière est guidée par réflexions
totales successives. Il existe un angle maximal d'injection, qui définit le
**cône d'acceptance** et l'**ouverture numérique** :

.. math::

   \mathrm{ON} = \sin \theta_{\max} = \sqrt{n_1^2 - n_2^2}.

On distingue les fibres **multimodes** (cœur de 20 à 500 µm) et
**monomodes** (cœur < 10 µm). Application : la fibroscopie (endoscopie).

Dispersion et prisme
--------------------

L'indice dépend de la longueur d'onde : c'est la **dispersion**
chromatique. En général, :math:`n` diminue quand :math:`\lambda` augmente :
le bleu est plus dévié que le rouge.

Un **prisme** est un milieu transparent limité par deux dioptres plans
formant un angle :math:`A`. Placé dans l'air, il dévie les rayons vers sa
base et étale les couleurs. Avec :math:`i, r` à l'entrée et :math:`i', r'`
à la sortie :

.. math::

   \sin i = n \sin r, \qquad \sin i' = n \sin r', \qquad
   r + r' = A, \qquad D = i + i' - A.

**L'arc-en-ciel** : la lumière solaire est réfractée, réfléchie puis de
nouveau réfractée dans les gouttes de pluie. La déviation dépend de la
couleur : l'observateur voit le rouge sous environ 42° et le bleu sous
40,5° par rapport à la direction opposée au Soleil, d'où le rouge à
l'extérieur de l'arc. L'arc secondaire, inversé, provient d'une double
réflexion dans les gouttes.

Systèmes optiques et lentilles minces
-------------------------------------

Un **système optique** est un ensemble de milieux transparents séparés par
des dioptres (système dioptrique), des miroirs (catoptrique) ou les deux
(catadioptrique). Il est **centré** s'il admet un axe de symétrie, l'**axe
optique**.

- Un **objet réel** se trouve avant la face d'entrée (faisceau incident
  divergent) ; un objet virtuel, après (faisceau incident convergent).
- Une **image réelle** se forme après la face de sortie (faisceau émergent
  convergent) et peut être observée sur un écran ; une image virtuelle ne
  le peut pas.

Une **lentille mince** est un milieu d'indice :math:`n > 1` limité par deux
dioptres sphériques, d'épaisseur faible devant leurs rayons de courbure.
Les lentilles à bords minces sont **convergentes**, à bords épais
**divergentes**. Points remarquables :

- le **centre optique** O : un rayon qui y passe n'est pas dévié ;
- le **foyer image** F' : un rayon parallèle à l'axe ressort en passant par
  F' ;
- le **foyer objet** F : un rayon qui y passe ressort parallèle à l'axe.

F et F' sont symétriques par rapport à O. La **distance focale image** est
:math:`f' = \overline{OF'}` (:math:`f' > 0` pour une lentille convergente,
:math:`< 0` pour une divergente) et la **vergence** :math:`V = 1/f'`
s'exprime en dioptries (m\ :sup:`−1`).

Construction d'une image
~~~~~~~~~~~~~~~~~~~~~~~~

Dans les **conditions de Gauss** (rayons proches de l'axe et peu inclinés),
un point objet donne un point image. Pour construire l'image B' de B, on
trace deux des trois rayons particuliers (par O, parallèle à l'axe, par F) ;
A' est sur l'axe à l'aplomb de B'.

.. figure:: ../figures/dmo_lentille.png
   :width: 80%

   Image d'un objet réel AB situé avant le foyer objet d'une lentille
   convergente : l'image A'B' est réelle et renversée.

Si l'objet est entre F et O, les rayons émergents divergent : l'image est
**virtuelle** et droite (principe de la loupe).

Relations de conjugaison (valeurs algébriques) :

.. math::

   \frac{1}{\overline{OA'}} - \frac{1}{\overline{OA}} = \frac{1}{f'}
   \quad \text{(Descartes)}, \qquad
   \overline{FA}\cdot\overline{F'A'} = -f'^2 \quad \text{(Newton)},

et grandissement :

.. math::

   \gamma = \frac{\overline{A'B'}}{\overline{AB}}
   = \frac{\overline{OA'}}{\overline{OA}}.

:math:`\gamma > 0` : image droite ; :math:`\gamma < 0` : image renversée.

Instruments d'optique
---------------------

L'œil
~~~~~

L'œil comporte une **cornée** (dioptre frontal), un **iris** qui règle
l'ouverture (pupille), un **cristallin** (lentille à focale variable) et la
**rétine** (écran relié au cerveau), le tout dans une cavité remplie d'un
liquide d'indice voisin de celui de l'eau.

- **Punctum proximum** P : point le plus proche vu net en accommodant
  (environ 25 cm pour un œil normal ; cette distance augmente avec l'âge).
- **Punctum remotum** R : point le plus éloigné vu net sans accommoder (à
  l'infini pour un œil normal).
- **Pouvoir séparateur** : angle minimal sous lequel deux points sont vus
  séparés, environ :math:`3 \times 10^{-4}` rad (1 minute d'arc).

Grandeurs caractéristiques d'un instrument
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pour un instrument qui donne d'un objet AB une image vue sous l'angle
:math:`\alpha'` :

- **puissance** :math:`P = \alpha'/\overline{AB}` (en dioptries) ;
- **grossissement** :math:`G = \alpha'/\alpha`, où :math:`\alpha` est
  l'angle sous lequel on voit l'objet à l'œil nu au punctum proximum
  (:math:`d_m = 25` cm) ;
- **latitude de mise au point** : distance entre les positions extrêmes de
  l'objet dont l'image est vue nette (entre R et P).

La loupe
~~~~~~~~

Lentille convergente de courte focale (2 à 20 cm). L'objet est placé entre
F et O ; l'œil observe l'image virtuelle, droite et agrandie. Pour une
image à l'infini, :math:`\alpha' = AB/f'` et le **grossissement
commercial** vaut :math:`G_c = d_m/f' = 1/(4 f')` (:math:`f'` en mètres).

Le microscope
~~~~~~~~~~~~~

L'**objectif** (focale de quelques mm, lentille :math:`L_1`) donne d'un
petit objet une image réelle, renversée et très agrandie
:math:`A_1B_1` ; l'**oculaire** (focale de l'ordre de 2 cm, lentille
:math:`L_2`) est une loupe qui en donne une image virtuelle. La distance
:math:`\Delta = \overline{F'_1F_2}` est l'**intervalle optique**. Si
:math:`A_1B_1` est au foyer objet de l'oculaire, l'image finale est à
l'infini et l'œil observe sans accommoder.

La puissance du microscope est :math:`P = |\gamma_1| \, P_2` (grandissement
de l'objectif fois puissance de l'oculaire) et son grossissement commercial
:math:`G = |\gamma_1| \, G_{c2}`.

**Pouvoir séparateur** : pour un microscope de puissance moyenne, la
résolution est limitée par l'œil (:math:`AB_{\min} = 3 \times 10^{-4}/P`) ;
pour un microscope de forte puissance, elle est limitée par la
**diffraction** (:doc:`05_diffraction`).

Exercices
---------

.. rubric:: Problème 1 : prisme et réflexion totale

Un prisme de verre d'indice :math:`n = 1{,}5`, placé dans l'air, est limité
par deux dioptres plans AB et AC faisant entre eux un angle de 30°. Un rayon
se propageant dans le verre atteint le dioptre AB au point I sous un angle
d'incidence :math:`i = 60^\circ`.

1. Calculer l'angle d'incidence limite correspondant à l'émergence rasante
   en I. En déduire le tracé du rayon à partir de I.
2. Le rayon issu de I rencontre le dioptre AC au point J. Quel est l'angle
   d'incidence en J ? Le rayon peut-il sortir par la face AC ? Si oui, sous
   quel angle ?
3. On place en I une goutte de liquide d'indice :math:`N`. Quelle doit être
   la valeur minimale de :math:`N` pour que le rayon sorte par la face AB ?

.. rubric:: Problème 2 : le microscope optique

Un microscope porte les indications ×40 sur l'objectif et ×10 sur
l'oculaire ; l'intervalle optique vaut :math:`\Delta = 16` cm. On le modélise
par deux lentilles minces convergentes. Il est réglé pour donner une image
à l'infini d'un objet réel AB perpendiculaire à l'axe, A étant placé sur
l'axe légèrement avant le foyer de l'objectif. L'image est observée par un
œil emmétrope placé au voisinage du foyer image de l'oculaire, qui voit net
entre :math:`d_m = 25` cm et l'infini.

1. Faire un schéma du dispositif (sans respecter l'échelle) et tracer la
   marche de deux rayons issus de B.
2. L'indication ×10 est le grossissement commercial de l'oculaire. En
   déduire sa distance focale :math:`f'_2`.
3. Le grandissement de l'objectif vaut :math:`|\gamma_1| = 40`. Calculer sa
   distance focale :math:`f'_1` puis la distance :math:`\overline{O_1A}`.
4. Déterminer la latitude de mise au point (expression littérale en
   fonction de :math:`f'_1`, :math:`f'_2`, :math:`d_m` et :math:`\Delta`,
   puis application numérique). Interpréter.
5. Calculer le grossissement commercial du microscope pour une image
   finale à l'infini.
