Chapitre III · Optique physique (1) : onde lumineuse et polarisation
====================================================================

.. admonition:: Objectifs
   :class: objectives

   - Écrire le champ d'une onde plane progressive et relier phase, chemin
     optique et différence de marche.
   - Définir l'intensité lumineuse et utiliser la notation complexe.
   - Définir le temps et la longueur de cohérence d'une source.
   - Décrire les états de polarisation rectiligne, circulaire et
     elliptique.
   - Expliquer la production de lumière polarisée par dichroïsme, par
     réflexion (angle de Brewster) et par biréfringence, et appliquer la loi
     de Malus.

L'optique ondulatoire
---------------------

Les interférences d'Young (1801) ne s'expliquent que si la lumière est une
onde. La lumière présente une **dualité onde-corpuscule** : l'aspect
ondulatoire domine dans le visible, d'où l'optique ondulatoire étudiée dans le chapitre III.

La lumière, onde électromagnétique
----------------------------------

D'après Maxwell, la lumière est la propagation couplée d'un champ électrique
et d'un champ magnétique. La plupart des interactions avec la matière ne
font intervenir que le champ électrique, qui sert donc à décrire la
lumière. Pour une **onde plane** se propageant selon :math:`Oz` dans un
milieu d'indice :math:`n` :

.. math::

   \vec E(z, t) = \vec E_0 \cos(\omega t - kz + \varphi_0), \qquad
   k = \frac{2\pi n}{\lambda} = \frac{n\omega}{c}.

Les vecteurs :math:`(\vec E, \vec B, \vec k)` forment un trièdre direct :
l'onde est **transverse**, :math:`\vec E` et :math:`\vec B` oscillent dans le
plan perpendiculaire à la direction de propagation. Dans le vide,
:math:`c = 1/\sqrt{\varepsilon_0 \mu_0}`.

Phase, chemin optique et différence de marche
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Le long de :math:`Oz`, l'onde est retardée de la phase
:math:`\varphi(z) = 2\pi n z/\lambda = 2\pi L/\lambda`, où
:math:`L = nz` est le **chemin optique** (ou marche optique). Pour deux ondes
identiques issues de :math:`S_1` et :math:`S_2` qui se rencontrent en un
point M, la **différence de marche** et le **déphasage** sont

.. math::

   \delta = L_2 - L_1, \qquad \Delta\varphi = \frac{2\pi\delta}{\lambda}.

Surfaces d'onde
~~~~~~~~~~~~~~~

Une **surface d'onde** est une surface de phase constante ; les vecteurs
d'onde lui sont perpendiculaires. Une **onde plane** (faisceau parallèle) a
des surfaces d'onde planes ; une **onde sphérique** (source ponctuelle), des
surfaces d'onde sphériques, d'amplitude décroissant en :math:`1/r`.

Intensité
~~~~~~~~~

Aucun détecteur ne suit les oscillations du champ (:math:`\sim 10^{15}` Hz) :
on mesure une **intensité** (ou éclairement, en W/cm²), puissance par unité de
surface, proportionnelle à la moyenne temporelle de :math:`E^2`. En notation
complexe :math:`\underline{E} = E_0 e^{i(\omega t - \varphi)}`, et en omettant
le facteur de proportionnalité :

.. math::

   I = \underline{E}\,\underline{E}^* = E_0^2.

Cohérence temporelle et spatiale
--------------------------------

Une source réelle émet des **trains d'onde** de durée moyenne
:math:`\tau_C`, le **temps de cohérence**, séparés par des sauts de phase
aléatoires. Leur longueur moyenne est la **longueur de cohérence**
:math:`\ell_C = c\,\tau_C`. Ces trains d'onde viennent de la durée de vie
finie (de l'ordre de la nanoseconde) des états excités des atomes : chaque
nouvelle émission démarre avec une phase aléatoire.

Une source de largeur spectrale :math:`\Delta\lambda` centrée sur
:math:`\lambda_0` a une longueur de cohérence

.. math::

   \ell_C \approx \frac{\lambda_0^2}{\Delta\lambda}.

Une source peu cohérente émet donc un large spectre. Les sources naturelles
ont :math:`\ell_C` de l'ordre du micromètre (lumière blanche) au
centimètre (raie spectrale) ; un laser peut atteindre des dizaines de
mètres.

Une source étendue est un ensemble de sources ponctuelles indépendantes. La
**longueur de cohérence spatiale** est la distance maximale entre deux
points de la source dont la différence de phase reste stable dans le temps.

La polarisation de la lumière
-----------------------------

Nature vectorielle de la lumière
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Le champ électrique et la direction de propagation définissent le **plan de
polarisation**. Une lumière polarisée n'est pas symétrique par rotation
autour de sa direction de propagation : par exemple, sa transmission par un
polaroïd dépend de l'orientation de celui-ci.

La **lumière naturelle** (Soleil, lampe) n'est pas polarisée : elle est
formée de trains d'onde très courts (~ns) devant le temps de réponse des
détecteurs, dont les plans de polarisation sont orientés au hasard.

Dans la nature, la lumière du ciel bleu est partiellement polarisée
(diffusion par les molécules), de même que la lumière réfléchie par la
neige ou l'eau. Les filtres polarisants des appareils photo et les lunettes
de glacier exploitent ces propriétés.

**Montage d'observation** : une source non polarisée, un **polariseur**
:math:`P_1` qui produit une lumière polarisée selon son axe, puis un
**analyseur** :math:`P_2` suivi d'un détecteur.

Représentation des états de polarisation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Dans le plan perpendiculaire à :math:`\vec k`, on décompose le champ selon
deux axes :

.. math::

   E_x = E_{0x}\cos(\omega t - kz), \qquad
   E_y = E_{0y}\cos(\omega t - kz - \varphi).

- :math:`\varphi = 0` (ou :math:`\pi`) : les deux composantes sont en phase,
  le champ oscille dans un plan fixe : **polarisation rectiligne**.
- :math:`\varphi = \pm\pi/2` et :math:`E_{0x} = E_{0y}` : le module du champ
  est constant et son extrémité décrit un cercle : **polarisation
  circulaire** (droite ou gauche selon le sens de rotation).
- cas général : l'extrémité du champ décrit une ellipse : **polarisation
  elliptique**.

.. figure:: ../figures/dmo_polarisation.png
   :width: 100%

   Trajectoire de l'extrémité du champ électrique dans le plan
   :math:`(E_x, E_y)` pour différents déphasages et amplitudes :
   rectiligne, circulaire, elliptique, elliptique inclinée.

Produire de la lumière polarisée
--------------------------------

Dichroïsme : le polaroïd
~~~~~~~~~~~~~~~~~~~~~~~~

Un matériau **dichroïque** absorbe davantage une direction de polarisation.
Dans un polaroïd, des micro-cristaux dichroïques alignés définissent l'axe du
polariseur : seule la composante du champ parallèle à cet axe est
transmise.

La lumière naturelle peut être vue comme la somme de deux ondes polarisées
orthogonalement, de même intensité et sans relation de phase : un
polariseur transmet donc :math:`I_0/2`, quelle que soit son orientation.

**Loi de Malus** : une lumière polarisée rectilignement d'intensité
:math:`I_1` traverse un analyseur dont l'axe fait l'angle :math:`\theta`
avec sa direction de polarisation. Seule la composante
:math:`E\cos\theta` est transmise :

.. math::

   I = I_1 \cos^2\theta.

Deux polariseurs **croisés** (:math:`\theta = 90^\circ`) éteignent la
lumière.

Réflexion sur un dioptre : l'angle de Brewster
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La réflectivité d'un dioptre dépend de la polarisation : polarisation
**p** (champ dans le plan d'incidence) ou **s** (perpendiculaire). Les
**formules de Fresnel** donnent les coefficients de réflexion en amplitude
(:math:`r` angle de réfraction) :

.. math::

   r_s = \frac{n_1\cos i - n_2\cos r}{n_1\cos i + n_2\cos r}, \qquad
   r_p = \frac{n_2\cos i - n_1\cos r}{n_2\cos i + n_1\cos r}.

Pour l'**angle de Brewster** :math:`i_B`, :math:`r_p = 0` : la lumière
réfléchie est entièrement polarisée **s**. Les rayons réfléchi et réfracté
sont alors perpendiculaires, et

.. math::

   \tan i_B = \frac{n_2}{n_1}.

.. figure:: ../figures/dmo_fresnel.png
   :width: 70%

   Réflectivités en intensité :math:`R_s = r_s^2` et :math:`R_p = r_p^2`
   d'un dioptre air/verre. :math:`R_p` s'annule à l'angle de Brewster
   (56,3°).

Un filtre polarisant orienté pour bloquer la polarisation s élimine les
reflets sur une vitrine ou sur l'eau.

Biréfringence
~~~~~~~~~~~~~

Dans un milieu cristallin **anisotrope**, l'indice dépend de la direction de
polarisation. Une lame à faces parallèles taillée dans un tel cristal
dédouble un faisceau non polarisé :

- le **rayon ordinaire**, non dévié, polarisé perpendiculairement au plan
  de section principale ;
- le **rayon extraordinaire**, dévié, polarisé dans ce plan.

Le plan de section principale contient l'**axe optique** du cristal et la
normale à la face d'entrée. Pour un faisceau parallèle à l'axe optique, le
cristal se comporte comme un milieu isotrope.
