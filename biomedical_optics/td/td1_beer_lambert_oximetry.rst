TD1 · Beer-Lambert law and oximetry
===================================

.. admonition:: Learning objectives
   :class: objectives

   - Use the Beer-Lambert law and convert :math:`\varepsilon` into
     :math:`\mu_a`.
   - Estimate penetration depths and measure the effect of scattering.
   - Compute the absorption of blood and estimate an oxygen saturation from
     measurements at two wavelengths.
   - Understand the principle of the pulse oximeter and its limits.

The session lasts 1.5 h: exercises 1, 2 and 4 are done in class, exercises 3
and 5 are left for personal work.

**Data.** Molar extinction coefficients of hemoglobin (decimal logarithm,
S. Prahl, OMLC), in :math:`\text{cm}^{-1}\,\text{M}^{-1}`:

.. list-table::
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

Hemoglobin concentration in whole blood: 150 g/L; molar mass of hemoglobin:
64 500 g/mol. :math:`\ln 10 \approx 2.303`.

.. figure:: ../figures/td1_wavelengths.png
   :width: 65%

   Extinction spectra of oxy- and deoxyhemoglobin between 600 and 1000 nm
   (Prahl). The dotted lines mark the wavelengths of the table.

The full spectra (250 to 1000 nm) and scripts to load them in Python and
MATLAB are given in :doc:`../cm/02_absorption`:
:download:`prahl_hemoglobin.csv <../figures/data/prahl_hemoglobin.csv>`,
:download:`hemoglobin_spectra.py`, :download:`hemoglobin_spectra.m`.

Exercise 1 · Spectrophotometry
------------------------------

A solution of oxyhemoglobin at :math:`c = 50\ \mu\text{M}` is placed in a
1 cm cuvette, in a spectrophotometer set at 800 nm.

1. Compute the absorbance :math:`A` and the transmitted fraction
   :math:`I/I_0`.
2. Compute the absorption coefficient :math:`\mu_a` of the solution in
   :math:`\text{cm}^{-1}`.
3. Above which concentration does the transmission fall below 10 %?

.. solution::

   1. :math:`A = \varepsilon c L = 816 \times 50\times10^{-6} \times 1
      = 0.0408`, so :math:`I/I_0 = 10^{-0.0408} = 0.910`: 91 % of the light
      is transmitted.
   2. :math:`\mu_a = \ln(10)\,\varepsilon\,c = 2.303 \times 816 \times
      50\times10^{-6} = 0.094\ \text{cm}^{-1}`. Check:
      :math:`e^{-0.094} = 0.910`.
   3. :math:`I/I_0 < 0.1` means :math:`A > 1`, so
      :math:`c > 1/(816 \times 1) = 1.23` mM.

Exercise 2 · Penetration depth
------------------------------

1. For a non-scattering medium with :math:`\mu_a = 0.1`, 1 and
   :math:`10\ \text{cm}^{-1}`, compute the depth at which the intensity is
   divided by :math:`e`, then by 100.
2. In tissue, light is also scattered. Far from the source, the fluence
   decreases as :math:`e^{-\mu_\text{eff} z}` with
   :math:`\mu_\text{eff} = \sqrt{3\mu_a(\mu_a + \mu_s')}` (see CM4).
   Compute the penetration depth :math:`\delta = 1/\mu_\text{eff}` for
   :math:`\mu_a = 0.1\ \text{cm}^{-1}` and :math:`\mu_s' = 10\
   \text{cm}^{-1}`. Compare with question 1 and comment.

.. solution::

   1. The :math:`1/e` depth is :math:`1/\mu_a` and the depth for a factor
      100 is :math:`\ln(100)/\mu_a = 4.6/\mu_a`:

      .. list-table::
         :header-rows: 1

         * - :math:`\mu_a` (:math:`\text{cm}^{-1}`)
           - :math:`1/e` depth
           - :math:`1/100` depth
         * - 0.1
           - 10 cm
           - 46 cm
         * - 1
           - 1 cm
           - 4.6 cm
         * - 10
           - 1 mm
           - 4.6 mm

   2. :math:`\mu_\text{eff} = \sqrt{3 \times 0.1 \times 10.1} = 1.74\
      \text{cm}^{-1}`, so :math:`\delta = 5.7` mm, about **17 times smaller**
      than without scattering. Scattering lengthens the photon paths, which
      increases the probability of absorption, and sends part of the light
      back towards the surface. The penetration depth in tissue is therefore
      not :math:`1/\mu_a`.

Exercise 3 · Absorption of blood (optional)
-------------------------------------------

1. Show that the molar concentration of hemoglobin in whole blood is
   :math:`c_\text{HbT} \approx 2.33` mM.
2. Compute the absorption coefficient of whole blood at 660 nm and 940 nm for
   an arterial saturation :math:`S = 98\,\%` and a venous saturation
   :math:`S = 70\,\%`.
3. At which wavelength is the absorption of blood the most sensitive to
   saturation? Why do pulse oximeters use 660 nm?
4. A tissue contains 2 % of blood with :math:`S = 70\,\%`. Compute the
   contribution of blood to :math:`\mu_a` at 660 nm and 850 nm.

.. solution::

   1. :math:`c_\text{HbT} = 150/64\,500 = 2.33 \times 10^{-3}` M.
   2. :math:`\mu_a = \ln(10)\, c_\text{HbT}\, [S\,\varepsilon_{\text{HbO}_2}
      + (1-S)\,\varepsilon_\text{Hb}]`:

      .. list-table::
         :header-rows: 1

         * - :math:`\lambda`
           - :math:`S = 98\,\%`
           - :math:`S = 70\,\%`
         * - 660 nm
           - 2.0 :math:`\text{cm}^{-1}`
           - 6.4 :math:`\text{cm}^{-1}`
         * - 940 nm
           - 6.4 :math:`\text{cm}^{-1}`
           - 5.7 :math:`\text{cm}^{-1}`

   3. At 660 nm, :math:`\mu_a` is multiplied by about 3 between arterial and
      venous blood, because :math:`\varepsilon_\text{Hb}` is ten times larger
      than :math:`\varepsilon_{\text{HbO}_2}`. At 940 nm, the variation is
      small and in the opposite direction. The pair 660 / 940 nm gives a large
      contrast, with wavelengths in the therapeutic window and cheap LEDs.
   4. :math:`0.02 \times 6.38 = 0.13\ \text{cm}^{-1}` at 660 nm and
      :math:`0.02 \times 5.08 = 0.10\ \text{cm}^{-1}` at 850 nm. These values
      are typical of soft tissue in the near infrared.

Exercise 4 · Tissue oximetry at two wavelengths
-----------------------------------------------

A diffuse reflectance measurement on a muscle gives the absorption
coefficients due to hemoglobin (the contribution of water has already been
subtracted):

.. math::

   \mu_a(750\ \text{nm}) = 0.1124\ \text{cm}^{-1}, \qquad
   \mu_a(850\ \text{nm}) = 0.1293\ \text{cm}^{-1}.

1. Write the linear system relating :math:`\mu_a(750)` and
   :math:`\mu_a(850)` to the concentrations :math:`[\text{HbO}_2]` and
   :math:`[\text{Hb}]`.
2. Solve it. Give :math:`[\text{HbO}_2]`, :math:`[\text{Hb}]`, the total
   hemoglobin concentration :math:`[\text{HbT}]` and the tissue oxygen
   saturation :math:`\text{StO}_2`.
3. The measurement at 850 nm is overestimated by 5 %. Recompute
   :math:`\text{StO}_2`.
4. Both measurements are now overestimated by 5 % (for instance, because
   the path length is wrong by 5 % at both wavelengths). Recompute
   :math:`\text{StO}_2` and :math:`[\text{HbT}]`. Conclude.
5. Why would the pair 800 / 850 nm be a poor choice?

.. solution::

   1. With :math:`x = [\text{HbO}_2]` and :math:`y = [\text{Hb}]`:

      .. math::

         \begin{cases}
         0.1124 = 2.303\,(518\,x + 1405.2\,y) \\
         0.1293 = 2.303\,(1058\,x + 691.3\,y)
         \end{cases}

   2. Solving (Cramer's rule or numerically):
      :math:`[\text{HbO}_2] = 40.0\ \mu\text{M}`,
      :math:`[\text{Hb}] = 20.0\ \mu\text{M}`,
      :math:`[\text{HbT}] = 60.0\ \mu\text{M}`,
      :math:`\text{StO}_2 = 40/60 = 66.7\,\%`.

      .. tab:: Python

         .. literalinclude:: td1_oximetry.py

      .. tab:: MATLAB

         .. literalinclude:: td1_oximetry.m

   3. With :math:`\mu_a(850) = 0.1358\ \text{cm}^{-1}`:
      :math:`[\text{HbO}_2] = 43.5\ \mu\text{M}`,
      :math:`[\text{Hb}] = 18.7\ \mu\text{M}`, :math:`\text{StO}_2 = 69.9\,\%`.
      A 5 % error at a single wavelength gives an error of about 3 points
      of saturation.
   4. Both concentrations are multiplied by 1.05:
      :math:`[\text{HbT}] = 63\ \mu\text{M}` (5 % error), but
      :math:`\text{StO}_2 = 66.7\,\%` **is unchanged**. Saturation is a
      ratio: an error common to all wavelengths cancels. This is why
      saturation is more robust than absolute concentrations. On the other
      hand, an error that depends on wavelength (path length that varies
      with :math:`\lambda` because of scattering) biases the saturation.
   5. At 800 nm the two spectra are almost equal (isosbestic point): the
      matrix is nearly singular. Its condition number is about 12, against 3
      for 750 / 850 nm, so measurement errors are amplified about 4 times
      more. The two wavelengths must be chosen on either side of the
      isosbestic point.

Exercise 5 · Pulse oximetry (optional)
--------------------------------------

A pulse oximeter measures the light transmitted through a finger at 660 nm and
940 nm. At each heartbeat, the arterial blood volume increases, which
increases absorption by :math:`\Delta\mu_a(\lambda)` over an effective path
length :math:`L`.

.. figure:: ../figures/cm02_pulse_oximeter.png
   :width: 100%

   Transmission pulse oximeter (left) and decomposition of the absorbance
   into a constant part (DC) and a pulsatile part (AC) (right).

1. Show that the relative variation of the transmitted intensity is
   :math:`\Delta I/I \approx -\Delta\mu_a\, L` when
   :math:`\Delta\mu_a L \ll 1`.
2. The oximeter computes the ratio of ratios
   :math:`R = (\Delta I/I)_{660} / (\Delta I/I)_{940}`. Assuming that
   :math:`L` is the same at both wavelengths and that
   :math:`\Delta\mu_a(\lambda)` is proportional to the absorption
   coefficient of arterial blood, express :math:`R` as a function of the
   arterial saturation :math:`S`.
3. Invert this relation to obtain :math:`S(R)`.
4. Compute :math:`R` for :math:`S = 98\,\%` and :math:`S = 70\,\%`. Which
   saturation corresponds to a measured :math:`R = 0.5`?
5. Commercial oximeters do not use this formula but an empirical calibration
   curve. Give two reasons.

.. solution::

   1. :math:`I = I_0 e^{-\mu_a L}`, so
      :math:`\ln I = \ln I_0 - \mu_a L` and
      :math:`\Delta I / I = \Delta(\ln I) = -\Delta\mu_a L`.
   2. :math:`\Delta\mu_a(\lambda) = \Delta V \cdot \mu_{a,\text{blood}}(\lambda,
      S)`, where :math:`\Delta V` is the change in blood volume fraction,
      the same at both wavelengths. :math:`L` and :math:`\Delta V` cancel:

      .. math::

         R = \frac{S\,\varepsilon_{\text{HbO}_2}(660)
                   + (1-S)\,\varepsilon_\text{Hb}(660)}
                  {S\,\varepsilon_{\text{HbO}_2}(940)
                   + (1-S)\,\varepsilon_\text{Hb}(940)}.

   3. Writing :math:`\varepsilon_{o,i}` and :math:`\varepsilon_{d,i}` for
      HbO\ :sub:`2` and Hb at wavelength :math:`i` (1 for 660 nm, 2 for
      940 nm):

      .. math::

         S = \frac{\varepsilon_{d,1} - R\,\varepsilon_{d,2}}
                  {(\varepsilon_{d,1} - \varepsilon_{o,1})
                   - R\,(\varepsilon_{d,2} - \varepsilon_{o,2})}.

   4. :math:`R(98\,\%) = 0.31` and :math:`R(70\,\%) = 1.13`. For
      :math:`R = 0.5`: :math:`S = 91\,\%`.

      .. figure:: ../figures/cm02_ratio_calibration.png
         :width: 60%

         Relation :math:`S(R)` obtained in question 3 (solid line),
         compared with a linear empirical approximation (dashed line).
   5. - In a scattering medium, the effective path length :math:`L` is
        **not the same** at 660 and 940 nm, because :math:`\mu_a` and
        :math:`\mu_s'` differ: the cancellation of question 2 is not
        exact.
      - Other effects are not modelled: pulsatile changes of the tissue
        geometry, venous pulsation, ambient light, the spectral width of the
        LEDs, and other absorbers (carboxyhemoglobin and methemoglobin, which
        a two-wavelength device cannot distinguish).
      - The calibration is done on healthy volunteers, mostly between 70 and
        100 % saturation. Studies have shown that pulse oximeters
        overestimate saturation more often in patients with darker skin,
        which has motivated new standards for calibration populations.
