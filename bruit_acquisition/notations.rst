Notations et unités
===================

Grandeurs du modèle linéaire
----------------------------

Les notations suivent celles de la norme EMVA 1288. Les signaux sont
exprimés en photons (p), en électrons (e⁻) ou en unités numériques (DN,
*digital numbers*).

.. list-table::
   :header-rows: 1
   :widths: 30 20 15 35

   * - Grandeur
     - Symbole
     - Unité
     - Remarque
   * - Nombre moyen de photons par pixel
     - :math:`\mu_p`
     - p
     - pendant le temps de pose
   * - Rendement quantique
     - :math:`\eta`
     - sans unité
     - :math:`\mu_e = \eta\,\mu_p`
   * - Nombre moyen de photoélectrons
     - :math:`\mu_e`
     - e⁻
     -
   * - Signal d'obscurité moyen
     - :math:`\mu_d`
     - e⁻
     - offset et courant d'obscurité
   * - Bruit d'obscurité (temporel)
     - :math:`\sigma_d`
     - e⁻
     - lecture et courant d'obscurité
   * - Gain de conversion
     - :math:`K`
     - DN/e⁻
     - souvent donné par son inverse en e⁻/DN
   * - Signal numérique moyen
     - :math:`\mu_y`
     - DN
     - :math:`\mu_{y,d}` dans l'obscurité
   * - Variance temporelle du signal
     - :math:`\sigma_y^2`
     - DN²
     - :math:`\sigma_{y,d}^2` dans l'obscurité
   * - Bruit de quantification
     - :math:`\sigma_q^2`
     - DN²
     - :math:`1/12` pour un pas de 1 DN
   * - Capacité de saturation
     - :math:`\mu_{e,\text{sat}}`
     - e⁻
     - *full well capacity*
   * - Courant d'obscurité
     - :math:`\mu_I`
     - e⁻/s
     - par pixel
   * - Non-uniformité d'obscurité
     - DSNU
     - e⁻ ou DN
     - écart-type spatial de l'offset
   * - Non-uniformité de réponse
     - PRNU
     - %
     - écart-type spatial relatif du gain
   * - Rapport signal sur bruit
     - SNR
     - sans unité
     - parfois en dB : :math:`20\log_{10}`

Grandeurs électriques
---------------------

.. list-table::
   :header-rows: 1
   :widths: 30 20 15 35

   * - Grandeur
     - Symbole
     - Unité
     - Remarque
   * - Photocourant
     - :math:`I_{ph}`
     - A
     -
   * - Courant d'obscurité
     - :math:`I_d`
     - A
     -
   * - Sensibilité
     - :math:`\mathcal{R}`
     - A/W
     - :math:`\mathcal{R} = \eta\,q\lambda/(hc)`
   * - Résistance de contre-réaction
     - :math:`R_f`
     - Ω
     - amplificateur transimpédance
   * - Densité spectrale de puissance
     - :math:`S(f)`
     - A²/Hz ou V²/Hz
     - unilatérale
   * - Densité spectrale d'amplitude
     - :math:`\sqrt{S(f)}`
     - :math:`\text{A}/\sqrt{\text{Hz}}`
     - ce que tracent les fiches techniques
   * - Bande passante équivalente de bruit
     - :math:`\Delta f`
     - Hz
     -
   * - Puissance équivalente de bruit
     - NEP
     - :math:`\text{W}/\sqrt{\text{Hz}}`
     - :math:`\sqrt{S_i}/\mathcal{R}`
   * - Facteur d'excès de bruit
     - :math:`F^2`
     - sans unité
     - multiplie la variance ; parfois noté :math:`F`
   * - Gain interne
     - :math:`G` ou :math:`M`
     - sans unité
     - PMT, APD, EMCCD
   * - Temps mort
     - :math:`\tau`
     - s
     - comptage de photons (chapitre 4)
   * - Temps d'intégration (Allan)
     - :math:`\tau`
     - s
     - chapitre 3

Constantes
----------

.. list-table::
   :header-rows: 1
   :widths: 40 20 40

   * - Constante
     - Symbole
     - Valeur
   * - Charge élémentaire
     - :math:`q`
     - :math:`1.602 \times 10^{-19}` C
   * - Constante de Boltzmann
     - :math:`k_B`
     - :math:`1.381 \times 10^{-23}\ \text{J}/\text{K}`
   * - Constante de Planck
     - :math:`h`
     - :math:`6.626 \times 10^{-34}\ \text{J}\cdot\text{s}`
   * - Vitesse de la lumière
     - :math:`c`
     - :math:`2.998 \times 10^{8}\ \text{m}/\text{s}`

.. note::

   Attention à la convention sur le facteur d'excès de bruit. Nous notons
   :math:`F^2` le facteur qui multiplie la variance (:math:`F^2 = 2` pour
   un EMCCD à fort gain). Certains ouvrages notent :math:`F` ce même
   facteur : vérifiez toujours la définition avant de comparer des
   valeurs.
