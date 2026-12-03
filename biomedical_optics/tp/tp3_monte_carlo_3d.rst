TP3 · 3D Monte Carlo simulations with MCX Cloud (3 h)
=====================================================

.. fr:: Objectifs du TP

   - Utiliser un code de Monte Carlo 3D de référence, **MCX**, sans
     installation, grâce à **MCX Cloud** : les simulations sont décrites
     dans un fichier JSON et s'exécutent sur des GPU distants depuis le
     navigateur.
   - Vérifier les lois du cours (atténuation diffuse, relation de
     similitude) dans un milieu homogène.
   - Simuler un vaisseau sanguin dans la peau et discuter le choix de la
     longueur d'onde en traitement laser.
   - Étudier la sensibilité d'une mesure de surface à une inclusion
     absorbante en profondeur (principe de la tomographie optique diffuse).

   L'analyse des résultats se fait en Python ou en MATLAB, au choix.

Introduction
------------

`MCX <https://mcx.space>`__ (Monte Carlo eXtreme, Q. Fang) is a GPU-accelerated
Monte Carlo code for photon transport in 3D voxelised media. It implements the
algorithm of :doc:`../cm/05_monte_carlo` (and of your own code in
:doc:`tp2_monte_carlo`) with a Henyey-Greenstein phase function, Fresnel
reflection at boundaries and Russian roulette.

`MCX Cloud <https://mcx.space/cloud>`__ runs MCX in a web browser: the
simulation is described by a JSON file, sent to GPUs in the cloud, and the
results can be viewed online or downloaded. No GPU and no installation are
needed on the lab computers.

Reference: Q. Fang and S. Yan, "MCX Cloud: a modern, scalable,
high-performance and in-browser Monte Carlo simulation platform with cloud
computing", *J. Biomed. Opt.* 27(8), 083008 (2022),
`doi:10.1117/1.JBO.27.8.083008 <https://doi.org/10.1117/1.JBO.27.8.083008>`__.

.. note::

   Before the session, the instructor checks the current MCX Cloud interface,
   whether an account is needed, and the limits on the number of photons per
   job. With 20 to 30 students submitting jobs at the same time, the queue can
   take a few minutes: submit your jobs early, and analyse the first results
   while the others run.

Files for this session
~~~~~~~~~~~~~~~~~~~~~~

- :download:`tp3_homogeneous.json <mcx/tp3_homogeneous.json>`: homogeneous
  semi-infinite medium (part 1);
- :download:`tp3_skinvessel_532nm.json <mcx/tp3_skinvessel_532nm.json>`: blood
  vessel in skin at 532 nm (part 2);
- :download:`tp3_inclusion.json <mcx/tp3_inclusion.json>`: absorbing inclusion
  in a breast-like medium (part 3);
- :download:`tp3_analysis.py <mcx/tp3_analysis.py>` and
  :download:`tp3_analysis.m <mcx/tp3_analysis.m>`: analysis scripts.

The MCX outputs are JNIfTI files (``.jnii``), a JSON-based format for
volumes. To read them, install ``jdata`` in Python (``pip install jdata``), or
`JSONLab <https://neurojson.org/download/jsonlab>`__ in MATLAB.

Running a simulation in MCX Cloud
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Open `mcx.space/cloud <https://mcx.space/cloud>`__ in a web browser.
2. Create a new MCX simulation and load or paste the content of the JSON
   file in the editor.
3. Check the 3D preview of the domain (shapes, source position).
4. Submit the job. When it is finished, look at the result in the online
   viewer, then download the output file (``.jnii``).

Give each simulation a different ``Session.ID``: it names the output file.

Part 0 · Anatomy of an MCX input file (15 min)
----------------------------------------------

Open ``tp3_homogeneous.json``. An MCX input has four required sections and
an optional one:

.. literalinclude:: mcx/tp3_homogeneous.json
   :language: json

- ``Domain``: the voxel grid. ``Dim`` is the number of voxels,
  ``LengthUnit`` the voxel size **in mm**, and ``Media`` the list of optical
  properties, **in** :math:`\text{mm}^{-1}`. Medium 0 is the outside
  (background) medium.
- ``Shapes``: builds the volume from simple shapes (``Grid``, ``ZLayers``,
  ``Sphere``, ``Cylinder``, ``Box``...). Each shape writes the label
  ``Tag`` (index in ``Media``) in the voxels it covers, in order.
- ``Session``: number of photons, random seed, output quantity
  (``"fluence"``, ``"flux"``, ``"energy"``...), Fresnel reflection at the
  boundary (``DoMismatch``).
- ``Forward``: time window, in seconds. A single gate (``Dt = T1``) gives the
  continuous-wave result.
- ``Optode``: source (``Type``, ``Pos`` and ``Dir`` in voxel units) and
  detectors.

.. fr::

   Attention aux unités : dans MCX, les coefficients sont en
   :math:`\text{mm}^{-1}` (et non en :math:`\text{cm}^{-1}` comme dans le
   cours), et les positions sont en voxels.

**Q0.1.** What are the physical dimensions of the domain? Which values of
:math:`\mu_a`, :math:`\mu_s`, :math:`g` and :math:`\mu_s'` are used, in
:math:`\text{cm}^{-1}`? What kind of tissue does it resemble?

**Q0.2.** The source is ``planar``, with two edge vectors ``Param1`` and
``Param2``. What does it model? Why is this convenient to compare with a 1D
diffusion model?

.. solution::

   **Q0.1.** :math:`100 \times 100 \times 120` voxels of 0.5 mm, that is
   :math:`5 \times 5 \times 6` cm. :math:`\mu_a = 0.1\ \text{cm}^{-1}`,
   :math:`\mu_s = 100\ \text{cm}^{-1}`, :math:`g = 0.9`, so
   :math:`\mu_s' = 10\ \text{cm}^{-1}`: a typical soft tissue in the near
   infrared (CM1).

   **Q0.2.** A uniform collimated beam over the whole top face. Far from the
   lateral edges, the problem depends only on depth :math:`z`: it is the 1D
   geometry of the diffusion solutions of CM4 and TD3.

Part 1 · Homogeneous medium: checking the theory (45 min)
---------------------------------------------------------

Submit ``tp3_homogeneous.json`` to MCX Cloud. When the job is done, look at
the fluence in the online viewer, then download the ``.jnii`` output and run:

.. tab:: Python

   .. code-block:: bash

      python tp3_analysis.py homogeneous tp3_homogeneous.jnii

.. tab:: MATLAB

   Run the section *Partie 1* of ``tp3_analysis.m``.

The script averages the fluence over the central :math:`1 \times 1` cm
column, plots it against depth and fits :math:`\ln\Phi(z)` between 10 and
40 mm.

**Q1.1.** Compute the theoretical effective attenuation coefficient
:math:`\mu_\text{eff} = \sqrt{3\mu_a(\mu_a + \mu_s')}` and the penetration
depth :math:`\delta = 1/\mu_\text{eff}`. Compare with the fit.

**Q1.2.** Describe the fluence near the surface (first 2 mm). Is the
fluence just below the surface larger or smaller than the incident
irradiance? Explain.

**Q1.3.** Why is the fit done between 10 and 40 mm only?

**Q1.4. Similarity relation.** Duplicate the simulation twice, changing only
the medium: (a) :math:`\mu_s = 1\ \text{mm}^{-1}`, :math:`g = 0`;
(b) :math:`\mu_s = 20\ \text{mm}^{-1}`, :math:`g = 0.95`. Change ``ID`` each
time. Compare the three depth profiles. Where are they identical, where do
they differ? Relate to CM3.

**Q1.5.** Double :math:`\mu_a`. By which factor should :math:`\delta`
change? Check.

.. solution::

   **Q1.1.** :math:`\mu_\text{eff} = \sqrt{3 \times 0.01 \times 1.01} =
   0.174\ \text{mm}^{-1}`, :math:`\delta = 5.7` mm. The fit should agree
   within a few percent; the difference comes from statistical noise (deep
   voxels receive few photons) and from the approximate nature of diffusion
   theory.

   **Q1.2.** The fluence rises below the surface, reaches a maximum at a depth
   of the order of :math:`1/\mu_s'` (1 mm), then decreases. The maximum is
   **larger than the incident irradiance**: light scattered back from deeper
   layers adds to the incident light, and internal reflection at the
   tissue-air boundary sends part of it back. This is important for
   dosimetry, for instance in photodynamic therapy.

   **Q1.3.** Near the surface (less than 2 or 3 :math:`\ell^*`), the diffusion
   approximation is not valid (collimated light, boundary). Very deep, the
   noise is large, and the bottom boundary (60 mm) lets photons escape, which
   lowers the fluence.

   **Q1.4.** The three media have the same :math:`\mu_s' = 1\ \text{mm}^{-1}`.
   Deeper than a few mm, the profiles are **identical**: only :math:`\mu_a`
   and :math:`\mu_s'` matter in the diffuse regime. Near the surface they
   differ, because the collimated beam keeps its direction longer when
   :math:`g` is large: :math:`\mu_s` and :math:`g` matter at distances below
   :math:`\ell^*`.

   **Q1.5.** :math:`\mu_\text{eff} = \sqrt{3 \times 0.02 \times 1.02} = 0.247\
   \text{mm}^{-1}`, so :math:`\delta` is divided by 1.42, close to
   :math:`\sqrt{2}`, and not by 2 as for the Beer-Lambert law.

Part 2 · A blood vessel in skin (60 min)
----------------------------------------

This geometry is the classical *skin-vessel* benchmark of S. Jacques (code
mcxyz), also distributed with MCX: a 1 mm cube of 5 µm voxels with a 100 µm
water layer, a 60 µm epidermis, the dermis, and a blood vessel of 200 µm
diameter along :math:`x`, centred at 0.5 mm depth. The source is a 0.6 mm
diameter disk at 532 nm, a wavelength used to treat vascular lesions such as
port-wine stains.

.. list-table:: Optical properties at 532 nm (from the mcxyz benchmark), in :math:`\text{mm}^{-1}`
   :header-rows: 1

   * - Label
     - Tissue
     - :math:`\mu_a`
     - :math:`\mu_s`
     - :math:`g`
   * - 1
     - Water / gel
     - :math:`3.6\times10^{-5}`
     - 1
     - 1
   * - 2
     - Blood
     - 23.05
     - 9.40
     - 0.9
   * - 3
     - Dermis
     - 0.0458
     - 35.65
     - 0.9
   * - 4
     - Epidermis
     - 1.657
     - 37.59
     - 0.9

Submit ``tp3_skinvessel_532nm.json``, then a copy with ``"OutputType":
"energy"`` (and another ``ID``). Run the ``vessel`` part of the analysis
script on both outputs.

**Q2.1.** Compute the absorption length :math:`1/\mu_a` of blood at 532 nm.
Compare with the vessel diameter. What do you expect for the distribution of
absorbed energy inside the vessel? Check on the energy map.

**Q2.2.** On the fluence map, describe the region below the vessel. What
are the consequences for a deeper vessel?

**Q2.3.** Compare the absorption coefficients of the epidermis and of blood.
Why is the epidermis a concern, in particular for patients with darker skin?
How is it protected in clinical practice?

**Q2.4. Change of wavelength.** Build a file for 800 nm. Use the following
rules:

- blood: :math:`\mu_a` from CM2 (whole blood at 800 nm);
- epidermis: :math:`\mu_a` dominated by melanin, scaling as
  :math:`\lambda^{-3}`;
- dermis: 0.2 % of blood and 65 % of water, with
  :math:`\mu_{a,\text{water}}(800\ \text{nm}) = 0.002\ \text{mm}^{-1}`;
- scattering of all tissues: :math:`\mu_s \propto \lambda^{-1.4}`, with the
  same :math:`g`.

Compute the new properties, run the simulation and compare the energy maps.
Discuss the choice of wavelength to treat superficial (port-wine stains) and
deeper vessels.

.. solution::

   **Q2.1.** :math:`1/\mu_a = 1/23 = 0.043` mm = 43 µm, about five times
   smaller than the vessel diameter. Light is absorbed in the **upper part of
   the vessel**: the absorbed energy is concentrated at the top of the
   vessel, and its bottom receives little light.

   **Q2.2.** Below the vessel, the fluence is strongly reduced: the vessel
   casts a **shadow**. A vessel located below another one, or a large
   vessel, is heated non-uniformly, and a deep vessel receives little light
   at 532 nm.

   **Q2.3.** Blood absorbs 14 times more than the epidermis per unit length,
   but the epidermis is crossed first by all the light and absorbs a
   significant part of it. Melanin absorption increases with pigmentation:
   darker skin absorbs more in the epidermis, with a risk of burns and
   pigmentation changes, and less light reaches the vessel. In practice, the
   epidermis is protected by **cooling** (cryogen spray, contact cooling) and
   by adapting the fluence and the pulse duration.

   **Q2.4.** Scattering factor :math:`(800/532)^{-1.4} = 0.565`, melanin
   factor :math:`(800/532)^{-3} = 0.294`:

   .. list-table:: Estimated properties at 800 nm (:math:`\text{mm}^{-1}`)
      :header-rows: 1

      * - Tissue
        - :math:`\mu_a`
        - :math:`\mu_s`
        - :math:`g`
      * - Blood
        - 0.436
        - 5.31
        - 0.9
      * - Dermis
        - :math:`0.002 \times 0.436 + 0.65 \times 0.002 = 0.0022`
        - 20.1
        - 0.9
      * - Epidermis
        - 0.487
        - 21.2
        - 0.9

   At 800 nm, the absorption length of blood (2.3 mm) is much larger than the
   vessel: the vessel is heated **uniformly** and casts almost no shadow, but
   its absorption is about 50 times weaker, so a much higher fluence is
   needed. The blood / dermis absorption ratio drops from about 500 at 532 nm
   to 200 at 800 nm: the treatment is less **selective**. Light also
   penetrates deeper in the dermis (:math:`1/\mu_\text{eff} \approx 9` mm
   against 1.4 mm at 532 nm). Short wavelengths (532 nm, 585 to 595 nm near
   the Q bands of hemoglobin) are used for small superficial vessels; longer
   wavelengths (755 to 1064 nm) for deeper and larger vessels.

Part 3 · Sensitivity to a deep absorbing inclusion (60 min)
-----------------------------------------------------------

A breast-like medium (:math:`\mu_a = 0.05\ \text{cm}^{-1}`,
:math:`\mu_s' = 10\ \text{cm}^{-1}`) of :math:`6 \times 3 \times 4` cm
contains a spherical inclusion of 5 mm radius, three times more absorbing
(a tumour with increased blood volume). A pencil beam enters the surface at
:math:`x = 20` mm. The inclusion is 10 mm away from the source laterally, and
its centre is at depth :math:`d` (10 mm in ``tp3_inclusion.json``).

1. Run ``tp3_inclusion.json``.
2. Run a **reference** simulation without inclusion: copy the file, set the
   properties of medium 2 equal to those of medium 1, and change ``ID`` to
   ``tp3_reference``.
3. Run two more simulations with the inclusion centred at
   :math:`d = 7.5` mm and :math:`d = 15` mm (change the third coordinate of
   ``"O"``, in voxels of 0.5 mm).
4. For each depth, run the ``inclusion`` part of the analysis script:

   .. code-block:: bash

      python tp3_analysis.py inclusion tp3_reference.jnii tp3_inclusion.jnii

   It computes the **contrast** :math:`C(\rho) = 1 - \Phi_\text{incl}(\rho) /
   \Phi_\text{ref}(\rho)` of the surface fluence as a function of the
   source-detector distance :math:`\rho`, along the line through the source
   and the inclusion.

**Q3.1.** Plot the maximum contrast against depth. How does it change? Why?

**Q3.2.** At which source-detector distance is the contrast maximum? How
does this distance change with depth? Relate to the "banana-shaped"
sensitivity region between a source and a detector in diffuse optics.

**Q3.3.** Measurement noise is about 1 % in a good continuous-wave system.
Up to which depth can this inclusion be detected? What limits the spatial
resolution of diffuse optical tomography (CM7)?

.. solution::

   **Q3.1.** The contrast decreases quickly with depth: fewer detected
   photons have visited the inclusion, and the perturbation they carry is
   spread over a larger area of the surface.

   **Q3.2.** The sensitivity of a source-detector pair is largest in a
   banana-shaped region joining them, whose depth increases with their
   distance. The contrast is therefore expected to be maximum when the
   inclusion lies roughly midway between source and detector
   (:math:`\rho \approx 20` mm here), and the optimal distance to increase
   with the depth of the inclusion. Large source-detector distances probe
   deeper tissue, at the cost of a lower signal and a higher noise.

   **Q3.3.** The inclusion is detectable as long as the maximum contrast
   remains larger than the noise (1 %): read the limiting depth on the plot
   of Q3.1. It also depends on the size and on the absorption contrast of the
   inclusion. The resolution of DOT is limited by the diffuse nature of
   light: the sensitivity of each source-detector pair is spread over a large
   volume, so the inverse problem is ill-posed and requires regularisation,
   which blurs the images (resolution of 5 to 10 mm at a few centimetres
   depth).

Report
------

.. fr:: Compte rendu

   Le compte rendu (4 pages maximum, en français ou en anglais) présente
   pour chaque partie les figures commentées et les réponses aux questions.
   Joindre les fichiers JSON modifiés : ils suffisent à reproduire les
   simulations, ce qui est l'un des intérêts de MCX et de MCX Cloud.

Resources
---------

- MCX documentation and examples: `github.com/fangq/mcx
  <https://github.com/fangq/mcx>`__ (sections *JSON input file format* and
  *Shape constructs* of the README; the ``example/skinvessel`` folder).
- S. L. Jacques, mcxyz and the skin-vessel benchmark,
  `OMLC <https://omlc.org/software/mc/mcxyz/index.html>`__.
- Q. Fang, D. A. Boas, "Monte Carlo simulation of photon migration in 3D
  turbid media accelerated by graphics processing units", *Opt. Express* 17,
  20178 (2009).
- CM3 :doc:`../cm/03_scattering`, CM4 :doc:`../cm/04_rte_diffusion`, CM5
  :doc:`../cm/05_monte_carlo`, CM7 :doc:`../cm/07_incoherent_imaging`.
