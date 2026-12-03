1 · Établissement de l'Équation du Transfert Radiatif
=====================================================

Introduction
------------

L'équation du transfert radiatif (ETR) est l'équation de bilan qui gouverne l'évolution
de la **luminance** :math:`I_\nu(\mathbf{r}, \hat{\mathbf{n}}, t)` d'un rayonnement se
propageant dans un milieu pouvant l'absorber, l'émettre et le diffuser. Son établissement
repose sur un bilan de photons dans un volume élémentaire de l'espace des phases
(position × direction × fréquence).

La grandeur :math:`I_\nu` représente l'énergie rayonnante transportée par unité de temps,
d'aire perpendiculaire, d'angle solide et d'intervalle de fréquence, dans la direction
:math:`\hat{\mathbf{n}}` au point :math:`\mathbf{r}` à l'instant :math:`t` :

.. math::

	dE = I_\nu(\mathbf{r}, \hat{\mathbf{n}}, t)\;\cos\theta\;dA\;d\Omega\;d\nu\;dt

En optique tissulaire, la source est le plus souvent monochromatique (laser) et la
diffusion est élastique : chaque longueur d'onde se traite séparément. **Dans la suite
du cours, on omet l'indice** :math:`\nu` et on note simplement :math:`I`, :math:`\Phi`,
:math:`\mu_a`, etc. Les notations communes à tous les chapitres sont rassemblées dans la
page :doc:`../notations`.

Grandeurs dérivées
------------------

L'intégration angulaire de :math:`I` donne les moments fondamentaux :

- **Fluence** :math:`\Phi = \int_{4\pi} I\,d\Omega` (W cm$^{-2}$)
- **Densité d'énergie** :math:`u = \Phi / c` (J cm$^{-3}$)
- **Vecteur flux** :math:`\mathbf{J} = \int_{4\pi} I\,\hat{\mathbf{n}}\,d\Omega` (W cm$^{-2}$)
- **Tenseur de pression** :math:`\mathbf{P} = \frac{1}{c}\int_{4\pi} I\,\hat{\mathbf{n}}\otimes\hat{\mathbf{n}}\,d\Omega`

Ici :math:`c` est la vitesse de la lumière **dans le milieu** (:math:`c = c_0/n`).

Bilan dans un Volume Élémentaire
---------------------------------

On considère un cylindre élémentaire de section :math:`dA`, de longueur :math:`ds = c\,dt`,
orienté selon $\hat{\mathbf{n}}$. Quatre processus contribuent au bilan d'énergie.

**Transport.** La propagation libre le long de :math:`\hat{\mathbf{n}}` contribue :

.. math::
	\left.\frac{\partial I}{\partial t}\right|_\text{transp} = -c\,\hat{\mathbf{n}}\cdot\nabla I

**Absorption.** Le milieu absorbe une fraction proportionnelle au coefficient
d'absorption :math:`\mu_a` (cm$^{-1}$) :

.. math::

	\left.\frac{\partial I}{\partial t}\right|_\text{abs} = -c\,\mu_a\,I

**Émission thermique.** En équilibre thermodynamique local (ETL), la loi de Kirchhoff
donne une émissivité égale à l'absorptivité, d'où :

.. math::

	\left.\frac{\partial I}{\partial t}\right|_\text{ém} = c\,\mu_a\,B_\nu(T)

où :math:`B_\nu(T) = \frac{2h\nu^3}{c^2}\frac{1}{e^{h\nu/k_BT}-1}` est la **fonction de Planck**.

.. note::

   À la température du corps (310 K), l'émission thermique est centrée vers
   10 µm et totalement négligeable dans le visible et le proche infrarouge. Ce terme est
   conservé ici pour donner la forme générale de l'ETR, mais **il est omis dans tous les
   chapitres suivants**, où la lumière provient uniquement de sources externes.

**Diffusion élastique.** Le milieu dévie les photons sans changer leur fréquence.
Deux contributions s'opposent : la *perte* hors de la direction :math:`\hat{\mathbf{n}}`
(coefficient de diffusion :math:`\mu_s`) et le *gain* par rediffusion depuis toutes
les directions :math:`\hat{\mathbf{n}}'`, pondéré par la **fonction de phase**
:math:`p(\hat{\mathbf{n}}',\hat{\mathbf{n}})` :

.. math::

	\left.\frac{\partial I}{\partial t}\right|_\text{diff}
	= c\,\mu_s\left[ -I(\hat{\mathbf{n}}) + \int_{4\pi} p(\hat{\mathbf{n}}',\hat{\mathbf{n}})\,I(\hat{\mathbf{n}}')\,\frac{d\Omega'}{4\pi}
	\right]

La fonction de phase est normalisée : :math:`\int_{4\pi} p\,d\Omega'/(4\pi) = 1`.

L'Équation du Transfert Radiatif
---------------------------------

En regroupant les quatre contributions, on obtient l'ETR :

.. math::

	\boxed{
	\frac{1}{c}\frac{\partial I}{\partial t}
	+ \hat{\mathbf{n}} \cdot \nabla I
	= -\mu_t\,I
	  + \mu_a\,B_\nu(T)
	  + \mu_s \int_{4\pi} p(\hat{\mathbf{n}}',\hat{\mathbf{n}})\,I(\hat{\mathbf{n}}')\,\frac{d\Omega'}{4\pi}
	  + q
	}

avec le **coefficient d'atténuation totale** (ou d'extinction) :math:`\mu_t = \mu_a + \mu_s`,
l'**albédo de diffusion simple** :math:`\varpi = \mu_s/\mu_t \in [0,1]`,
et :math:`q` un terme de source externe (laser, etc.).

Profondeur Optique et Solution Formelle
----------------------------------------

La **profondeur optique** le long du rayon est :math:`d\tau = \mu_t\,ds`.
Un milieu est *optiquement mince* si :math:`\tau \ll 1` (photons libres)
et *optiquement épais* si :math:`\tau \gg 1` (nombreuses interactions).

La solution formelle intégrée le long du rayon (en régime stationnaire) est :

.. math::

	I(\tau) = I(0)\,e^{-\tau}
	+ \int_0^{\tau} S(\tau')\,e^{-(\tau-\tau')}\,d\tau'

avec la **fonction source**

.. math::

	S = \frac{1}{\mu_t}\left[\mu_a\,B_\nu(T)
	+ \mu_s \int_{4\pi} p(\hat{\mathbf{n}}',\hat{\mathbf{n}})\,I(\hat{\mathbf{n}}')\,\frac{d\Omega'}{4\pi}
	+ q\right].

Pour une diffusion isotrope (:math:`p = 1`), le terme de diffusion devient
:math:`\varpi\,\Phi/(4\pi)`.

Fonctions de Phase
-------------------

**Diffusion isotrope** : :math:`p = 1`. Bonne approximation pour les très petites particules
(:math:`x = 2\pi a/\lambda \ll 1`), dont la diffusion est symétrique avant-arrière.

**Henyey–Greenstein (1941)** : modèle analytique très utilisé en milieux biologiques et nuageux,

.. math::

	p_\text{HG}(\cos\theta) = \frac{1-g^2}{\left(1+g^2-2g\cos\theta\right)^{3/2}}

où :math:`g = \langle\cos\theta\rangle \in [-1,1]` est le **facteur d'anisotropie**.
Pour les tissus biologiques, :math:`g \approx 0{,}9` (diffusion fortement vers l'avant).

Coefficients Réduits
---------------------

En diffusion anisotrope, on définit le **coefficient de diffusion réduit**
:math:`\mu_s' = \mu_s(1-g)` et le **coefficient d'atténuation réduit**
:math:`\mu_t' = \mu_a + \mu_s'`.
Le **libre parcours moyen de transport** :math:`\ell^* = 1/\mu_t'` est l'échelle au-delà
de laquelle le rayonnement perd la mémoire de sa direction initiale — c'est la
condition de validité de l'approximation de diffusion (voir :doc:`../da/03_approximation_diffusion`).

Équations de Moments
---------------------

L'intégration angulaire de l'ETR génère une hiérarchie. Les deux premiers moments sont :

.. math::

	\frac{\partial u}{\partial t} + \nabla\cdot\mathbf{J}
	= c\,\mu_a(4\pi B_\nu - c\,u) + c\int_{4\pi} q\,d\Omega

.. math::

	\frac{1}{c^2}\frac{\partial \mathbf{J}}{\partial t} + \nabla\cdot\mathbf{P}
	= -\mu_t'\,\frac{\mathbf{J}}{c}

La seconde équation suppose une source :math:`q` isotrope ; le coefficient
:math:`\mu_t' = \mu_a + \mu_s(1-g)` y apparaît parce que la diffusion ne redistribue
qu'une fraction :math:`g` du flux dans sa direction initiale.

Ces équations sont exactes mais **non fermées** : :math:`\mathbf{P}` dépend de :math:`I`.
La fermeture d'Eddington (approximation de diffusion) est présentée dans
:doc:`../da/03_approximation_diffusion`.

.. seealso::

   :doc:`02_fluorescence_etr` — extension à la fluorescence (couple d'ETR).

   :doc:`../da/03_approximation_diffusion` — réduction de l'ETR à une équation de diffusion.
