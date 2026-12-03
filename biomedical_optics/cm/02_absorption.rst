CM2 · Absorption
================

.. fr:: Objectifs de la séance

   - Définir le coefficient d'absorption et établir la loi de Beer-Lambert.
   - Passer du coefficient d'extinction molaire :math:`\varepsilon` (chimie)
     au coefficient d'absorption :math:`\mu_a` (optique des tissus).
   - Connaître les principaux chromophores des tissus et leurs spectres.
   - Comprendre le principe de l'oxymétrie à deux longueurs d'onde.
   - Connaître les limites de la loi de Beer-Lambert dans un milieu diffusant.

Physical origin of absorption
-----------------------------

A molecule absorbs a photon of energy :math:`h\nu` when this energy matches
a transition between two of its energy levels:

- **electronic transitions** (UV and visible): conjugated systems such as the
  porphyrin ring of hemoglobin, melanin, bilirubin, carotenoids;
- **vibrational overtones and combinations** (near infrared): O-H bonds of
  water, C-H bonds of lipids.

After absorption, the molecule returns to its ground state, mainly by
**non-radiative relaxation** (the energy becomes heat), sometimes by emitting
a **fluorescence** photon, or by transferring the energy to oxygen
(photosensitisers used in photodynamic therapy).

The absorption coefficient
--------------------------

Consider a medium containing absorbing molecules of number density
:math:`\rho` (:math:`\text{cm}^{-3}`), each with an absorption
**cross-section** :math:`\sigma_a` (:math:`\text{cm}^2`). The absorption
coefficient is

.. math::

   \mu_a = \rho\, \sigma_a \quad (\text{cm}^{-1}).

It is the **probability of absorption per unit path length**: a photon
travelling a short distance :math:`\mathrm{d}z` is absorbed with probability
:math:`\mu_a\,\mathrm{d}z`.

The Beer-Lambert law
--------------------

For a collimated beam of intensity :math:`I(z)` crossing a non-scattering
absorbing medium, the intensity lost in the slab :math:`[z, z+\mathrm{d}z]`
is

.. math::

   \mathrm{d}I = -\mu_a\, I(z)\, \mathrm{d}z,

which integrates into the **Beer-Lambert law**:

.. math::
   :label: beer_lambert

   I(z) = I_0\, e^{-\mu_a z}.

The **absorption length** :math:`1/\mu_a` is the distance after which the
intensity is divided by :math:`e`.

.. figure:: ../figures/cm02_beer_lambert.png
   :width: 65%

   Beer-Lambert decay for several absorption coefficients.

The chemist's form
~~~~~~~~~~~~~~~~~~

In chemistry and in spectrophotometry, the law is written with **decimal
logarithms** and molar concentrations:

.. math::

   A = \log_{10}\frac{I_0}{I} = \varepsilon\, c\, L,

where :math:`A` is the **absorbance** (or optical density, OD),
:math:`\varepsilon` the **molar extinction coefficient**
(:math:`\text{cm}^{-1}\,\text{M}^{-1}`), :math:`c` the molar concentration
(M) and :math:`L` the path length (cm). Comparing with :eq:`beer_lambert`:

.. math::
   :label: mua_epsilon

   \mu_a = \ln(10)\, \varepsilon\, c \approx 2.303\, \varepsilon\, c.

.. warning::

   Always check whether a tabulated coefficient uses the natural logarithm
   (:math:`\mu_a`, used in tissue optics) or the decimal logarithm
   (:math:`\varepsilon`, used in chemistry). Forgetting the factor
   :math:`\ln 10` is the most common error in tissue spectroscopy.

Mixtures
~~~~~~~~

Absorption coefficients of independent chromophores **add up**:

.. math::
   :label: mixture

   \mu_a(\lambda) = \ln(10) \sum_i \varepsilon_i(\lambda)\, c_i.

This linearity is the basis of all spectroscopic methods: measuring
:math:`\mu_a` at :math:`N` wavelengths gives :math:`N` linear equations, from
which up to :math:`N` concentrations can be estimated.

.. fr::

   La loi de Beer-Lambert relie l'atténuation à la concentration. Le
   coefficient d'absorption :math:`\mu_a` (logarithme népérien, optique) et
   le coefficient d'extinction molaire :math:`\varepsilon` (logarithme
   décimal, chimie) diffèrent d'un facteur :math:`\ln 10 \approx 2.303`.
   Les contributions des chromophores s'additionnent, ce qui permet de
   remonter aux concentrations à partir de mesures à plusieurs longueurs
   d'onde.

Tissue chromophores
-------------------

Hemoglobin
~~~~~~~~~~

Hemoglobin carries oxygen in red blood cells. Its absorption spectrum
depends on its oxygenation state:

- **oxyhemoglobin** (HbO\ :sub:`2`): Soret band at 415 nm, Q bands at 542 and
  577 nm, low absorption in the red, slowly increasing in the near infrared;
- **deoxyhemoglobin** (Hb): Soret band at 430 nm, a single Q band around
  555 nm, **much stronger absorption than HbO**\ :sub:`2` **in the red**
  (about 10 times at 660 nm), small peak at 760 nm;
- the two spectra cross at **isosbestic points** (around 800 nm in the near
  infrared), where absorption does not depend on oxygenation.

.. figure:: ../figures/cm02_hemoglobin_spectra.png
   :width: 100%

   Molar extinction coefficients of oxy- and deoxyhemoglobin (decimal
   logarithm, data compiled by S. Prahl, OMLC). Left: from 250 to 1000 nm,
   logarithmic scale, with the Soret and Q bands. Right: red and near
   infrared on a linear scale, with the values of the table below (markers)
   and the near-infrared isosbestic point.

**Spectra data and code.** The full spectra (250 to 1000 nm, every 2 nm)
can be downloaded as a CSV file:
:download:`prahl_hemoglobin.csv <../figures/data/prahl_hemoglobin.csv>`
(columns: wavelength in nm, :math:`\varepsilon_{\text{HbO}_2}`,
:math:`\varepsilon_\text{Hb}` in :math:`\text{cm}^{-1}\,\text{M}^{-1}`,
decimal logarithm). The scripts below load the file, plot the spectra and the
absorption coefficient of whole blood for several saturations, and
interpolate the values at any wavelength.

.. tab:: Python

   :download:`hemoglobin_spectra.py <../td/hemoglobin_spectra.py>`

   .. literalinclude:: ../td/hemoglobin_spectra.py
      :language: python

.. tab:: MATLAB

   :download:`hemoglobin_spectra.m <../td/hemoglobin_spectra.m>`

   .. literalinclude:: ../td/hemoglobin_spectra.m
      :language: matlab

.. fr::

   Les spectres complets de l'oxy- et de la désoxyhémoglobine sont fournis
   en CSV, avec un script Python et MATLAB qui les charge et les trace. Ils
   servent dans le :doc:`../td/td1_beer_lambert_oximetry` pour lire
   :math:`\varepsilon` à d'autres longueurs d'onde que celles du tableau.

.. list-table:: Molar extinction coefficients (Prahl, OMLC), in :math:`\text{cm}^{-1}\,\text{M}^{-1}`
   :header-rows: 1

   * - :math:`\lambda` (nm)
     - :math:`\varepsilon_{\text{HbO}_2}`
     - :math:`\varepsilon_{\text{Hb}}`
   * - 660
     - 319.6
     - 3226.6
   * - 750
     - 518
     - 1405.2
   * - 800
     - 816
     - 761.7
   * - 850
     - 1058
     - 691.3
   * - 940
     - 1214
     - 693.0

The absorption coefficient of whole blood (hemoglobin concentration
150 g/L, molar mass 64 500 g/mol, hence :math:`c \approx 2.33` mM) with
oxygen saturation :math:`S` is

.. math::

   \mu_{a,\text{blood}}(\lambda) = \ln(10)\, c_\text{Hb,tot}
   \left[S\, \varepsilon_{\text{HbO}_2}(\lambda)
   + (1-S)\, \varepsilon_\text{Hb}(\lambda)\right].

At 800 nm this gives :math:`\mu_{a,\text{blood}} \approx 4.4\
\text{cm}^{-1}`, independent of :math:`S`.

.. figure:: ../figures/cm02_blood_saturation.png
   :width: 65%

   Absorption coefficient of whole blood as a function of oxygen saturation.
   At 660 nm absorption decreases strongly with saturation; at 940 nm it
   increases slightly; at 800 nm (isosbestic) it does not change.

Other chromophores
~~~~~~~~~~~~~~~~~~

- **Water** makes up 60 to 80 % of most soft tissues. It absorbs weakly in
  the visible and near infrared (:math:`\mu_a` of the order of
  :math:`0.02\ \text{cm}^{-1}` at 800 nm), with absorption bands at 970,
  1200, 1450 and 1940 nm. It sets the upper limit of the therapeutic window.
- **Lipids** absorb around 930 nm and 1210 nm; important in breast and
  adipose tissue.
- **Melanin**, in the epidermis, absorbs over the whole visible range with an
  absorption that decreases with wavelength, approximately as a power law
  (Jacques 2013 uses :math:`\mu_{a,\text{mel}} \propto \lambda^{-3}`). Its
  concentration varies strongly with skin type, which is a known source of
  bias in pulse oximetry.
- **Bilirubin** (blue, about 460 nm) and **carotenoids**, used in neonatal
  jaundice monitoring.
- **Cytochrome c oxidase**, a mitochondrial enzyme with a weak band around
  830 nm, related to cellular metabolism.

Tissue absorption model
~~~~~~~~~~~~~~~~~~~~~~~

A tissue is modelled as a mixture of these components, each with a volume
fraction:

.. math::

   \mu_a(\lambda) = B\, \mu_{a,\text{blood}}(\lambda, S)
   + W\, \mu_{a,\text{water}}(\lambda)
   + F\, \mu_{a,\text{fat}}(\lambda)
   + M\, \mu_{a,\text{mel}}(\lambda) + \dots

where :math:`B` is the blood volume fraction (typically 1 to 5 %),
:math:`W` the water fraction, :math:`F` the fat fraction and :math:`M` the
melanosome volume fraction in the epidermis.

**Example.** For a tissue with :math:`B = 2\,\%` and :math:`S = 70\,\%`,
blood contributes :math:`\mu_a \approx 0.13\ \text{cm}^{-1}` at 660 nm and
:math:`0.10\ \text{cm}^{-1}` at 850 nm.

.. figure:: ../figures/cm02_tissue_absorption.png
   :width: 65%

   Absorption spectrum of a tissue with 2 % blood at 70 % saturation and
   75 % water. Blood dominates below 900 nm; water dominates above, with its
   absorption band at 970 nm.

.. fr::

   Les chromophores principaux sont l'**hémoglobine** (oxygénée ou non),
   l'**eau**, les **lipides** et la **mélanine**. Dans le rouge, la
   désoxyhémoglobine absorbe environ dix fois plus que l'oxyhémoglobine :
   c'est ce contraste qu'exploite l'oxymétrie. Vers 800 nm, les deux formes
   absorbent autant (point isobestique).

Oximetry
--------

Two-wavelength principle
~~~~~~~~~~~~~~~~~~~~~~~~

If the only absorbers are HbO\ :sub:`2` and Hb, measuring :math:`\mu_a` at two
wavelengths :math:`\lambda_1` and :math:`\lambda_2` gives the linear system

.. math::

   \begin{pmatrix} \mu_a(\lambda_1) \\ \mu_a(\lambda_2) \end{pmatrix}
   = \ln(10)
   \begin{pmatrix}
     \varepsilon_{\text{HbO}_2}(\lambda_1) & \varepsilon_\text{Hb}(\lambda_1) \\
     \varepsilon_{\text{HbO}_2}(\lambda_2) & \varepsilon_\text{Hb}(\lambda_2)
   \end{pmatrix}
   \begin{pmatrix} [\text{HbO}_2] \\ [\text{Hb}] \end{pmatrix}.

Inverting it gives both concentrations, the **total hemoglobin**
:math:`[\text{HbT}] = [\text{HbO}_2] + [\text{Hb}]` and the **oxygen
saturation**

.. math::

   S = \frac{[\text{HbO}_2]}{[\text{HbO}_2] + [\text{Hb}]}.

The system is well conditioned when the two wavelengths are on either side
of the isosbestic point, where the spectra of Hb and HbO\ :sub:`2` differ
most.

.. figure:: ../figures/cm02_blood_spectra.png
   :width: 65%

   Absorption spectrum of whole blood for several oxygen saturations. All the
   curves cross near 800 nm (isosbestic point). Below, absorption decreases
   with saturation; above, it increases slightly. The wavelengths of pulse
   oximeters (660 and 940 nm) are marked.

Pulse oximetry
~~~~~~~~~~~~~~

A pulse oximeter shines red (around 660 nm) and infrared (around 940 nm)
light through a finger or an earlobe. Most of the attenuation is constant
(tissue, venous blood); only the **arterial blood volume changes** with the
heartbeat. The pulsatile (AC) part of the signal, normalised by the constant
(DC) part, is proportional to the change in arterial absorption:

.. math::

   \frac{\Delta I}{I} \approx -\Delta\mu_a\, L.

.. figure:: ../figures/cm02_pulse_oximeter.png
   :width: 100%

   Left: transmission pulse oximeter. Two LEDs (660 and 940 nm) illuminate a
   finger and a photodiode measures the transmitted light. Right:
   decomposition of the absorbance over time. Only the arterial blood
   volume varies with the heartbeat (AC part); tissue, bone, venous blood and
   the constant part of arterial blood give the DC part.

The **ratio of ratios**

.. math::

   R = \frac{(\text{AC}/\text{DC})_{660}}{(\text{AC}/\text{DC})_{940}}

removes the unknown path length :math:`L` if it is the same at both
wavelengths, and depends only on the arterial saturation
:math:`S_\text{p}\text{O}_2`.

.. figure:: ../figures/cm02_ppg.png
   :width: 100%

   Simulated photoplethysmograms at 660 and 940 nm. At high saturation
   (left), the red signal varies much less than the infrared one, because
   oxygenated blood absorbs little at 660 nm, and :math:`R` is small. At
   75 % saturation (right), the two signals have similar amplitudes and
   :math:`R` is close to 1.

In practice, because the path length differs between wavelengths in a
scattering medium, the relation :math:`S(R)` is
**calibrated empirically** on volunteers. This is studied in
:doc:`../td/td1_beer_lambert_oximetry`.

.. figure:: ../figures/cm02_ratio_calibration.png
   :width: 60%

   Relation between the ratio of ratios :math:`R` and the saturation. Solid
   line: Beer-Lambert law with the same path length at both wavelengths.
   Dashed line: a linear approximation often quoted for empirical
   calibrations; real calibration curves depend on the device. The
   difference between the two curves comes from scattering, which makes the
   path length depend on the wavelength.

Limits of the Beer-Lambert law in tissue
----------------------------------------

The Beer-Lambert law assumes a **collimated, monochromatic beam in a
homogeneous, non-scattering medium**, with a linear response (no
saturation). In tissue:

- **scattering** lengthens the photon paths: the mean path length is much
  larger than the source-detector distance;
- part of the light is **lost by scattering** and never reaches the
  detector, even without absorption;
- the medium is **heterogeneous** (blood is concentrated in vessels).

.. figure:: ../figures/cm02_photon_paths.png
   :width: 85%

   Paths of the photons detected 10 mm away from the source in diffuse
   reflectance (Monte Carlo simulation, isotropic scattering,
   :math:`\mu_s' = 1\ \text{mm}^{-1}`, :math:`\mu_a = 0.01\
   \text{mm}^{-1}`). Colour: density of the paths of all detected photons;
   blue lines: two individual paths. The detected photons explore a
   banana-shaped region a few millimetres deep. Their mean path length is
   about six times the source-detector distance (the DPF defined below).

The **modified Beer-Lambert law** (MBLL), used in near-infrared spectroscopy,
accounts for these effects empirically:

.. math::

   \text{OD} = \log_{10}\frac{I_0}{I}
   = \varepsilon\, c\, d\, \text{DPF} + G,

where :math:`d` is the source-detector distance, :math:`\text{DPF}` the
**differential path length factor** (typically 4 to 6 in adult head tissue),
which accounts for path lengthening, and :math:`G` an unknown geometry and
scattering loss term. Since :math:`G` is unknown, only **changes** in
concentration can be measured:

.. math::

   \Delta\text{OD} = \varepsilon\, \Delta c\, d\, \text{DPF}.

A rigorous treatment of absorption in scattering media requires the transport
models of :doc:`04_rte_diffusion` and :doc:`05_monte_carlo`.

.. fr::

   Dans un tissu, la loi de Beer-Lambert n'est **pas directement
   applicable** : la diffusion allonge les trajets des photons et fait perdre
   une partie de la lumière. La loi de Beer-Lambert modifiée introduit un
   facteur d'allongement (DPF) et ne permet de mesurer que des
   **variations** de concentration.

Summary
-------

- :math:`\mu_a = \rho\,\sigma_a = \ln(10)\,\varepsilon\,c`, in
  :math:`\text{cm}^{-1}`.
- Beer-Lambert: :math:`I = I_0 e^{-\mu_a z}` for a collimated beam in a
  non-scattering medium.
- Absorption coefficients of chromophores add up; tissue absorption is
  dominated by hemoglobin (visible, red), water and lipids (beyond 900 nm),
  and melanin (epidermis).
- Oximetry exploits the difference between the spectra of Hb and
  HbO\ :sub:`2` around the isosbestic point at 800 nm.
- In scattering tissue, the Beer-Lambert law must be modified or replaced by
  a transport model.

Further reading
---------------

- Wang & Wu, chapter 1.
- Bigio & Fantini, chapters 2 and 3.
- S. L. Jacques, "Optical properties of biological tissues: a review",
  *Phys. Med. Biol.* 58, R37 (2013), section on absorption.
