Chapitre III · Optique physique (2) : interférences
===================================================

.. admonition:: Objectifs
   :class: objectives

   - Établir la formule des interférences à deux ondes et définir le
     contraste.
   - Énoncer les conditions d'observation des interférences (cohérence,
     division du front d'onde ou de l'amplitude).
   - Calculer la différence de marche et l'interfrange pour les fentes
     d'Young, une lame à faces parallèles, un coin d'air et un
     interféromètre de Michelson.
   - Calculer l'intensité diffractée par N fentes et utiliser l'équation
     fondamentale du réseau.
   - Exploiter un spectre cannelé pour mesurer une épaisseur.

Le phénomène d'interférence
---------------------------

On éclaire un écran percé de deux fentes fines avec une lumière
monochromatique. Dans la zone où les deux faisceaux transmis se
recouvrent, on n'observe pas un éclairement uniforme (comme le prévoit la
projection géométrique) mais une alternance de **franges** brillantes et
sombres.

Superposition de deux ondes
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Soient deux ondes de même pulsation, de champs complexes
:math:`\underline{E}_1 = E_1 e^{i(\omega t - \varphi_1)}` et
:math:`\underline{E}_2 = E_2 e^{i(\omega t - \varphi_2)}`. Ce sont **les
champs qui s'ajoutent**, pas les intensités :

.. math::

   I = |\underline{E}_1 + \underline{E}_2|^2
     = I_1 + I_2 + 2\sqrt{I_1 I_2}\cos\Delta\varphi, \qquad
   \Delta\varphi = \varphi_2 - \varphi_1 = \frac{2\pi\delta}{\lambda}.

- **Interférence constructive** (ondes en phase) : :math:`\delta = p\lambda`,
  :math:`p` entier, :math:`I_{\max} = (\sqrt{I_1} + \sqrt{I_2})^2`.
- **Interférence destructive** (opposition de phase) :
  :math:`\delta = (p + \tfrac12)\lambda`,
  :math:`I_{\min} = (\sqrt{I_1} - \sqrt{I_2})^2`.

Le nombre :math:`p = \delta/\lambda` est l'**ordre d'interférence**. Le
**contraste** (ou visibilité) des franges est

.. math::

   V = \frac{I_{\max} - I_{\min}}{I_{\max} + I_{\min}}
     = \frac{2\sqrt{I_1 I_2}}{I_1 + I_2}.

Il vaut 1 pour deux ondes de même intensité. Le terme d'interférence est
proportionnel à :math:`\sqrt{I_2}` : une onde très faible produit des
franges bien plus visibles que sa propre intensité (principe de la
détection interférométrique, utilisé en OCT).

On rencontre des interférences dans la nature : couleurs des bulles de
savon, irisations d'une tache d'huile, reflets d'un disque compact.

Conditions d'observation
~~~~~~~~~~~~~~~~~~~~~~~~

Deux ondes interfèrent si :

1. elles ont la **même fréquence** ;
2. leurs polarisations ne sont **pas orthogonales** ;
3. elles sont **cohérentes** : leur différence de phase est stable dans le
   temps, ce qui impose :math:`|\delta| < \ell_C`.

Deux sources indépendantes ne sont jamais cohérentes. On obtient deux ondes
cohérentes à partir d'une même source :

- par **division du front d'onde** : deux sources secondaires prises sur
  une même surface d'onde (fentes d'Young) ;
- par **division d'amplitude** : réflexions et transmissions successives
  d'un même rayon (lames, Michelson).

Interférences non localisées : les fentes d'Young
-------------------------------------------------

Une source ponctuelle :math:`S_0` éclaire deux fentes fines :math:`F_1` et
:math:`F_2` distantes de :math:`d`. On observe sur un écran à la distance
:math:`D \gg d`. Les interférences sont **non localisées** : on les observe
partout où les deux ondes se recouvrent.

Pour une source sur l'axe, dans l'air, en un point M d'abscisse :math:`x`
(:math:`x \ll D`) :

.. math::

   \delta = \frac{d\,x}{D}, \qquad
   I(x) = 2I_0\left[1 + \cos\left(\frac{2\pi d x}{\lambda D}\right)\right].

Les franges sont rectilignes, équidistantes, d'**interfrange**

.. math::

   i = \frac{\lambda D}{d}.

Si la source est décalée de :math:`y` à la distance :math:`D'` des fentes,
il s'ajoute la différence de marche :math:`d\,y/D'` : la figure se décale.

**En lumière blanche**, l'interfrange dépend de :math:`\lambda` (plus grand
pour le rouge). La frange centrale (:math:`\delta = 0`) est blanche pour
toutes les longueurs d'onde ; de part et d'autre, quelques franges irisées,
puis un brouillage (« blanc d'ordre supérieur ») dès que
:math:`\delta` dépasse la longueur de cohérence (~1 µm).

.. figure:: ../figures/dmo_young.png
   :width: 80%

   Franges d'Young simulées (:math:`d = 0{,}5` mm, :math:`D = 1` m) en
   lumière monochromatique (haut) et en lumière blanche (bas).

Interférences localisées
------------------------

Lame à faces parallèles : franges d'égale inclinaison
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Une lame mince d'épaisseur :math:`e` et d'indice :math:`n`, éclairée par une
source étendue, divise un rayon incident (angle :math:`i`, angle réfracté
:math:`r`) en rayons réfléchis :math:`R_1, R_2` et transmis
:math:`T_1, T_2`, parallèles et cohérents (division d'amplitude). Ils
interfèrent à l'infini, ou dans le plan focal d'une lentille.

- En **réflexion** (lame dans l'air), la réflexion sur la face supérieure
  ajoute :math:`\lambda/2` :

  .. math::

     \delta_R = 2ne\cos r + \frac{\lambda}{2}.

- En **transmission** : :math:`\delta_T = 2ne\cos r`.

**Règle de réflexion** : une réflexion sur un milieu plus réfringent
introduit un déphasage :math:`\pi` (retard :math:`\lambda/2`) ; aucun sur
un milieu moins réfringent.

La différence de marche ne dépend que de l'inclinaison : ce sont des
**franges d'égale inclinaison** (anneaux de Haidinger dans le plan focal
d'une lentille). Les figures en réflexion et en transmission sont
**complémentaires**.

Coin d'air : franges d'égale épaisseur
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Deux lames de verre ayant une arête commune et faisant un très petit angle
:math:`\varepsilon` forment un coin d'air. Éclairé en incidence quasi
normale, il donne des franges **localisées au voisinage du coin**, chaque
frange correspondant à une épaisseur :math:`e(x) = \varepsilon x` donnée :
ce sont des **franges d'égale épaisseur** (de Fizeau), d'interfrange

.. math::

   i = \frac{\lambda}{2\varepsilon}.

Une bulle ou une lame de savon verticale, plus mince en haut qu'en bas,
montre des franges d'égale épaisseur colorées en lumière blanche ; la zone
la plus mince (:math:`e \ll \lambda`) apparaît noire en réflexion à cause
du terme :math:`\lambda/2`.

L'interféromètre de Michelson
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Deux miroirs plans perpendiculaires :math:`M_1` et :math:`M_2` et une
**lame séparatrice** à 45°. L'un des miroirs et l'image de l'autre par la
séparatrice forment une **lame d'air** d'épaisseur :math:`e` :

.. math::

   \delta = 2e\cos i.

- Miroirs parallèles : **anneaux d'égale inclinaison**. Quand on augmente
  :math:`e`, les anneaux grandissent et de nouveaux anneaux apparaissent au
  centre ; quand on diminue :math:`e`, ils disparaissent au centre. Le
  défilement de :math:`N` anneaux correspond à un déplacement du miroir de
  :math:`N\lambda/2` : on mesure des déplacements avec une précision d'une
  fraction de longueur d'onde.
- Miroir légèrement incliné : **coin d'air**, franges d'égale épaisseur.

Le Michelson est à la base de la **tomographie par cohérence optique**
(OCT). Avec une source de faible cohérence, les franges n'apparaissent que
si :math:`|\delta| < \ell_C` : la position du miroir de référence pour
laquelle on voit des franges repère la profondeur d'un réflecteur dans le
tissu, avec une résolution de l'ordre de :math:`\ell_C`.

.. figure:: ../figures/dmo_coherence.png
   :width: 80%

   Intensité en sortie d'un Michelson en fonction de la différence de
   marche : avec une source très cohérente (haut), les franges existent
   pour tout :math:`\delta` ; avec une source large bande (bas, diode
   superluminescente), elles n'existent que sur une longueur de cohérence.

Interférences à ondes multiples
-------------------------------

N fentes
~~~~~~~~

On généralise les fentes d'Young à :math:`N` fentes fines, de pas
:math:`d`, observées à l'infini dans la direction :math:`\theta`. Deux
ondes voisines sont déphasées de
:math:`\Delta\varphi = 2\pi d\sin\theta/\lambda` ; la somme d'une suite
géométrique donne

.. math::

   I(\theta) = a^2 \,
   \frac{\sin^2(N\Delta\varphi/2)}{\sin^2(\Delta\varphi/2)}.

- **Franges principales** pour :math:`\Delta\varphi = 2p\pi`, d'intensité
  :math:`N^2 a^2` ;
- entre deux franges principales, :math:`N - 1` zéros et :math:`N - 2`
  **franges secondaires** de faible intensité ;
- les franges principales s'affinent quand :math:`N` augmente : le premier
  zéro est à :math:`\Delta(\sin\theta) = \lambda/(Nd)`.

.. figure:: ../figures/dmo_n_fentes.png
   :width: 75%

   Intensité normalisée pour 2 et 7 fentes : les franges principales sont
   au même endroit, mais beaucoup plus fines pour N = 7, avec 5 franges
   secondaires entre elles.

Le réseau de diffraction
~~~~~~~~~~~~~~~~~~~~~~~~

Un **réseau** comporte un grand nombre de traits par millimètre
(:math:`\rho = 1/d`), chacun se comportant comme une fente. Pour un réseau,
:math:`\theta` est grand : on ne peut pas confondre :math:`\sin\theta` et
:math:`\theta`. Sous incidence normale, les maxima vérifient l'**équation
fondamentale du réseau** :

.. math::

   \sin\theta_p = p\,\rho\,\lambda, \qquad p = 0, \pm1, \pm2, \ldots

Pour :math:`p \ne 0`, la direction dépend de :math:`\lambda` : le réseau
disperse la lumière. Sa **dispersion angulaire**

.. math::

   \frac{\mathrm{d}\theta}{\mathrm{d}\lambda} = \frac{p\,\rho}{\cos\theta_p}

augmente avec la densité de traits et l'ordre : c'est l'élément dispersif
des **spectromètres à réseau**.

.. _dmo-spectres-canneles:

Complément : les spectres cannelés
----------------------------------

Définition et origine
~~~~~~~~~~~~~~~~~~~~~

On éclaire un interféromètre à deux ondes (lame mince, Michelson, fentes
d'Young observées en un point fixe) en lumière blanche et on analyse la
lumière sortante avec un spectromètre. Le spectre présente une alternance de
maxima et de minima en fonction de :math:`\lambda` : ce sont les
**cannelures**.

La différence de marche :math:`\delta` est fixée par la géométrie et ne
dépend pas de :math:`\lambda` (on néglige la dispersion). Le déphasage
:math:`2\pi\delta/\lambda`, lui, en dépend : chaque longueur d'onde
interfère avec elle-même.

.. math::

   I(\lambda) = S(\lambda)\left[1 + V\cos\left(\frac{2\pi\delta}{\lambda}
   \right)\right], \qquad p(\lambda) = \frac{\delta}{\lambda},

où :math:`S(\lambda)` est le spectre de la source. L'ordre diminue quand
:math:`\lambda` augmente : deux maxima successifs ont des ordres entiers
consécutifs.

Position et espacement des cannelures
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Cannelures brillantes : :math:`\lambda_p = \delta/p` ; sombres :
  :math:`\lambda = \delta/(p + \tfrac12)`.
- Ne pas oublier le :math:`\lambda/2` de réflexion, qui échange cannelures
  brillantes et sombres.
- Deux cannelures voisines (ordres :math:`p` et :math:`p+1`) :

  .. math::

     \Delta\lambda = \lambda_p - \lambda_{p+1}
     = \frac{\lambda_p\lambda_{p+1}}{\delta} \approx \frac{\lambda^2}{\delta}.

  L'approximation commet une erreur relative d'environ :math:`1/p`. L'écart
  n'est **pas constant** en :math:`\lambda` : il croît comme
  :math:`\lambda^2`. Plus :math:`\delta` est grand, plus les cannelures sont
  serrées.
- En **nombre d'onde** :math:`\sigma = 1/\lambda`, le spectre est
  strictement périodique, de période :math:`\Delta\sigma = 1/\delta`.

.. figure:: ../figures/dmo_spectre_cannele.png
   :width: 80%

   Spectre cannelé simulé pour :math:`\delta = 17{,}5\ \mu`\ m, (a) en
   fonction de :math:`\lambda`, (b) en fonction de :math:`\sigma`. Les points
   marquent les 11 maxima entre 500 et 700 nm.

Mesure d'une épaisseur
~~~~~~~~~~~~~~~~~~~~~~

Entre :math:`\lambda_a` et :math:`\lambda_b > \lambda_a`, on compte
:math:`N` **intervalles** entre maxima. En écrivant que :math:`\delta` est
le même aux deux bornes (:math:`p_a\lambda_a = p_b\lambda_b`) et que
:math:`p_a - p_b = N` :

.. math::

   \delta = \frac{N\lambda_a\lambda_b}{\lambda_b - \lambda_a}, \qquad
   e = \frac{\delta}{2n}

pour une lame d'indice :math:`n` sous incidence normale. C'est une mesure
d'épaisseur **sans contact**. Piège classique : 11 maxima correspondent à
10 intervalles.

Conditions d'observation
~~~~~~~~~~~~~~~~~~~~~~~~

1. Une **source à large spectre**, pour couvrir plusieurs cannelures ; une
   source monochromatique ne donne qu'un point du spectre.
2. Un **spectromètre assez résolu** : au moins deux pixels par cannelure,
   :math:`\delta\lambda_{\text{pixel}} \le \lambda^2/(2\delta)`. De façon
   équivalente, la lumière reçue par un pixel doit rester cohérente sur
   :math:`\delta`.

En résumé : :math:`\ell_C(\text{source}) \ll \delta \le
\ell_C(\text{pixel})/2`.

**Pourquoi l'œil ne voit pas les cannelures** : l'œil intègre toute la bande
400–700 nm, de longueur de cohérence :math:`\ell_C \approx 1\ \mu`\ m
:math:`\ll \delta` ; les franges de toutes les couleurs se brouillent. Un
pixel de spectromètre ne reçoit qu'une bande de 2 nm environ
(:math:`\ell_C \approx 180\ \mu`\ m :math:`> \delta`) : les interférences
subsistent dans chaque bande. Si :math:`\delta` est petit
(:math:`\lesssim 1\ \mu`\ m), il y a peu de cannelures dans le visible et
l'œil voit des **couleurs interférentielles** (lame de savon, couche
lipidique des larmes).

Exemple : le film lacrymal
~~~~~~~~~~~~~~~~~~~~~~~~~~

La couche aqueuse des larmes (:math:`n_A = 1{,}337`) est comprise entre
l'air et la cornée (:math:`n_C = 1{,}376`). Les deux réflexions se font
sur un milieu plus réfringent : les deux déphasages :math:`\pi` se
compensent et :math:`\delta = 2n_A e_A`. Le comptage des cannelures entre
deux longueurs d'onde donne alors l'épaisseur de la couche aqueuse, par la
méthode ci-dessus : c'est l'objet de l'exercice 2 du
:doc:`TD <../td/td_optique_ondulatoire>`.

Ouverture : l'OCT spectrale
~~~~~~~~~~~~~~~~~~~~~~~~~~~

En OCT spectrale, un réflecteur situé à la profondeur :math:`z` joue le rôle
de la lame : le spectre de l'interféromètre est cannelé avec
:math:`\delta = 2z`. Chaque profondeur donne une période de cannelures ; une
transformée de Fourier du spectre (hors programme) sépare les réflecteurs et
donne le profil en profondeur. La profondeur maximale est fixée par
l'échantillonnage du spectromètre :
:math:`z_{\max} = \lambda^2/(4\,\delta\lambda_{\text{pixel}})`.

.. admonition:: À retenir
   :class: tip

   - :math:`p = \delta/\lambda` varie avec :math:`\lambda` ;
     :math:`\Delta\lambda \approx \lambda^2/\delta` ; spectre périodique en
     :math:`\sigma`, de période :math:`1/\delta`.
   - :math:`\delta = N\lambda_a\lambda_b/(\lambda_b - \lambda_a)` et
     :math:`e = \delta/(2n)`.
   - Pièges : oublier le :math:`\lambda/2` de réflexion, compter les maxima
     au lieu des intervalles, croire l'écart constant en :math:`\lambda`.
