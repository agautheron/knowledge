Notations
=========

Cette page rassemble les notations communes à tous les chapitres du cours. Elles
suivent l'usage de l'optique biomédicale (coefficients notés $\mu$), le même que
dans le cours :doc:`/biomedical_optics/index`.

Le rayonnement est supposé **monochromatique** : l'indice de fréquence $\nu$
n'apparaît qu'au début du :doc:`base/01_etablissement_etr`, puis il est omis.
L'**émission thermique** (fonction de Planck $B_\nu(T)$) n'est écrite qu'au
chapitre 1 ; elle est négligeable en optique tissulaire et omise ensuite.

Grandeurs radiométriques
------------------------

.. list-table::
   :header-rows: 1
   :widths: 18 52 30

   * - Symbole
     - Grandeur
     - Unité usuelle
   * - $I(\mathbf{r},\hat{\mathbf{n}},t)$
     - Luminance (énergie par unité de temps, d'aire perpendiculaire et d'angle solide)
     - W cm$^{-2}$ sr$^{-1}$
   * - $\Phi = \int_{4\pi} I\,d\Omega$
     - Fluence (taux de fluence)
     - W cm$^{-2}$
   * - $\mathbf{J} = \int_{4\pi} I\,\hat{\mathbf{n}}\,d\Omega$
     - Vecteur flux (densité de courant de photons)
     - W cm$^{-2}$
   * - $u = \Phi/c$, $\mathbf{P}$
     - Densité d'énergie, tenseur de pression radiative
     - J cm$^{-3}$
   * - $F_0$
     - Irradiance du faisceau collimaté incident
     - W cm$^{-2}$
   * - $R$, $T$
     - Réflectance et transmittance diffuses
     - W cm$^{-2}$ (ou sans unité si normalisées)
   * - $c = c_0/n$
     - Vitesse de la lumière dans le milieu d'indice $n$
     - cm s$^{-1}$

Propriétés optiques
-------------------

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Symbole
     - Définition
   * - $\mu_a$
     - Coefficient d'absorption (cm$^{-1}$ ou mm$^{-1}$)
   * - $\mu_s$
     - Coefficient de diffusion
   * - $\mu_t = \mu_a + \mu_s$
     - Coefficient d'atténuation totale (extinction)
   * - $\varpi = \mu_s/\mu_t$
     - Albédo de diffusion simple
   * - $p(\hat{\mathbf{n}}',\hat{\mathbf{n}})$
     - Fonction de phase, normalisée par $\int_{4\pi} p\,d\Omega'/(4\pi) = 1$
   * - $g = \langle\cos\theta\rangle$
     - Facteur d'anisotropie
   * - $\mu_s' = \mu_s(1-g)$
     - Coefficient de diffusion réduit
   * - $\mu_t' = \mu_a + \mu_s'$
     - Coefficient d'atténuation réduit
   * - $\ell^* = 1/\mu_t'$
     - Libre parcours moyen de transport
   * - $\tau$, $d\tau = \mu_t\,ds$
     - Profondeur optique
   * - $q$
     - Source externe dans l'ETR (par unité de volume et d'angle solide)

.. warning::

   $\mu_t$ (non réduit) et $\mu_t'$ (réduit) sont deux grandeurs différentes. Les
   chapitres de diffusion (3 à 9) n'utilisent que $\mu_t'$, qui fixe la profondeur
   $z_0 = 1/\mu_t'$ de la source isotrope équivalente. Les chapitres DOM (10 et 11)
   utilisent $\mu_t$, qui définit la profondeur optique.

Approximation de la diffusion
-----------------------------

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Symbole
     - Définition
   * - $D = 1/(3\mu_t')$
     - Coefficient de diffusion (cm)
   * - $\delta = \sqrt{D/\mu_a}$
     - Longueur de pénétration diffuse ; $\mu_\text{eff} = 1/\delta$
   * - $S$
     - Terme source isotrope de l'équation de diffusion
   * - $z_0 = 1/\mu_t'$
     - Profondeur de la source isotrope équivalente (méthode des dipôles)
   * - $z_b = 2AD$
     - Distance extrapolée ; $A$ coefficient de désaccord d'indice
   * - $r_\pm$, $\rho_\pm$
     - Distances aux sources réelle et image
   * - $\boldsymbol{\rho}$, $\rho$
     - Position et distance transverses (coordonnées cylindriques $\rho, \phi, z$)
   * - $s_r$, $\alpha = \sqrt{s_r^2 + 1/\delta^2}$
     - Fréquence spatiale radiale (transformée de Hankel) et constante d'atténuation associée
   * - $\omega$
     - Pulsation de modulation (domaine fréquentiel) ; les grandeurs modulées portent un tilde

Fluorescence
------------

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Symbole
     - Définition
   * - indices $x$, $m$
     - Excitation ($\lambda_x$) et émission ($\lambda_m$) : $I_x$, $\Phi_x$, $\mu_{ax}$, $\mu_{sx}'$, $D_x$, $\delta_x$, $z_{0x}$…
   * - $\mu_{af}$
     - Coefficient d'absorption du fluorophore à $\lambda_x$
   * - $\mu_{ax}^\text{tot} = \mu_{ax} + \mu_{af}$
     - Absorption totale à l'excitation
   * - $\mu_{tx}' = \mu_{ax}^\text{tot} + \mu_{sx}'$, $\mu_{tm}' = \mu_{am} + \mu_{sm}'$
     - Coefficients d'atténuation réduits
   * - $\eta$, $\tau_f$
     - Rendement quantique et temps de vie de fluorescence
   * - $q_m$
     - Source de fluorescence dans l'ETR d'émission

Méthode des ordonnées discrètes
-------------------------------

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Symbole
     - Définition
   * - $\mu = \cos\theta$
     - Cosinus directeur (**sans indice** ; à distinguer des coefficients $\mu_a, \mu_s, \mu_t$)
   * - $\mu_i$, $w_i$
     - Nœuds et poids de la quadrature de Gauss-Legendre à $N$ points
   * - $I_i(\tau) = I(\tau,\mu_i)$
     - Luminance dans la direction discrète $i$
   * - $\mathbf{M}$, $\mathbf{P}$, $\mathbf{A}$
     - Matrices diagonale des $\mu_i$, de diffusion, et du système $d\mathbf{I}/d\tau = \mathbf{A}\,\mathbf{I}$
   * - $S$
     - Fonction source de l'ETR 1D
