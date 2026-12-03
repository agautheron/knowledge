CM1 · Light-tissue interaction: an introduction
===============================================

.. fr:: Objectifs de la séance

   - Situer l'optique biomédicale parmi les modalités d'imagerie médicale.
   - Connaître les phénomènes d'interaction lumière-tissu : réflexion,
     absorption, diffusion, fluorescence, effets thermiques.
   - Définir les grandeurs de base (:math:`\mu_a`, :math:`\mu_s`,
     :math:`g`, :math:`\mu_s'`) et retenir leurs ordres de grandeur.
   - Comprendre l'origine de la « fenêtre thérapeutique » et les régimes
     balistique et diffusif.

Why use light in medicine?
--------------------------

Optical methods occupy a specific place among medical imaging modalities:

.. list-table::
   :header-rows: 1
   :widths: 25 25 25 25

   * - Modality
     - Probe
     - Contrast
     - Typical resolution / depth
   * - X-ray CT
     - Ionising photons (keV)
     - Electron density
     - 0.5 mm / whole body
   * - MRI
     - Radiofrequency + magnetic field
     - Proton density, relaxation times
     - 1 mm / whole body
   * - Ultrasound
     - Acoustic waves (MHz)
     - Acoustic impedance
     - 0.1 to 1 mm / 10 cm
   * - **Optical**
     - **Photons (≈ 1 to 3 eV)**
     - **Absorption, scattering, fluorescence**
     - **1 µm to 1 cm / 1 mm to 5 cm**

The advantages of light are:

- it is **non-ionising** (photon energy of a few eV, compared to tens of keV
  for X-rays);
- it gives a **molecular contrast**: the absorption spectrum identifies
  chromophores such as oxy- and deoxyhemoglobin, and fluorescence reveals
  specific molecules;
- it is **fast and inexpensive**: LEDs, laser diodes and cameras are cheap,
  compact and allow real-time measurements at the bedside;
- it offers a **wide range of resolutions**, from subcellular (microscopy)
  to centimetric (diffuse imaging).

The main limitation is **scattering**: tissue is turbid, and after about
one millimetre almost no photon has kept its initial direction. Imaging deep
tissue with light therefore requires either very selective detection of
unscattered photons (microscopy, OCT) or models of diffuse light propagation
(near-infrared spectroscopy, diffuse optical tomography). The trade-off
between **depth and resolution** is the common thread of this course.

Light-tissue interactions
-------------------------

When a light beam hits tissue, several phenomena take place.

.. figure:: ../figures/cm01_interactions.png
   :width: 85%

   Main light-tissue interactions: specular reflection at the surface,
   refraction, absorption, multiple scattering (which produces the diffuse
   reflectance), fluorescence, and ballistic photons that cross the tissue
   without being scattered.

**Reflection and refraction** at the surface. The refractive index of tissue
is about :math:`n \approx 1.33` to :math:`1.45`. At normal incidence from
air, the Fresnel reflection coefficient is

.. math::

   R = \left(\frac{n - 1}{n + 1}\right)^2 \approx 2 \text{ to } 3\,\%.

At oblique incidence, the reflectance depends on the polarisation of the
light (Fresnel equations). For the component polarised perpendicular to the
plane of incidence (s, or TE) and the component polarised in this plane
(p, or TM):

.. math::

   R_s = \left(\frac{n_1\cos\theta_i - n_2\cos\theta_t}
                    {n_1\cos\theta_i + n_2\cos\theta_t}\right)^2,
   \qquad
   R_p = \left(\frac{n_2\cos\theta_i - n_1\cos\theta_t}
                    {n_2\cos\theta_i + n_1\cos\theta_t}\right)^2,

where the transmission angle :math:`\theta_t` is given by the Snell-Descartes
law :math:`n_1 \sin\theta_i = n_2 \sin\theta_t`. For unpolarised light,
:math:`R = (R_s + R_p)/2`.

.. figure:: ../figures/cm01_fresnel.png
   :width: 100%

   Fresnel reflectance as a function of the angle of incidence, for a tissue
   of index 1.4. Left: light entering the tissue from air. :math:`R_p`
   vanishes at the Brewster angle :math:`\theta_B = \arctan(n_2/n_1)`.
   Right: light leaving the tissue. Beyond the critical angle
   :math:`\theta_c = \arcsin(n_2/n_1)`, the light is totally reflected.

Two consequences matter in practice:

- at incidence close to normal, only a few percent of the light is
  reflected; this **specular reflection** carries no information on the
  tissue and is often rejected with crossed polarisers;
- inside the tissue, diffuse light reaches the surface at all angles. Only
  photons inside the **escape cone** (:math:`\theta < \theta_c \approx 46°`)
  leave the tissue; the others are reflected back. This internal reflection
  is taken into account in the boundary conditions of the diffusion model
  (:doc:`04_rte_diffusion`).

**Absorption.** A photon gives its energy to a molecule, which goes to an
excited state. The energy is then released mostly as heat, sometimes as a
fluorescence photon, or used in a photochemical reaction. Absorption is
described by the **absorption coefficient** :math:`\mu_a`
(:doc:`02_absorption`).

**Elastic scattering.** The photon changes direction without losing energy,
because of refractive index fluctuations in the tissue (membranes, nuclei,
mitochondria, collagen fibres). It is described by the **scattering
coefficient** :math:`\mu_s` and the **phase function**
(:doc:`03_scattering`).

**Inelastic scattering and emission.** Fluorescence (absorption followed by
emission at a longer wavelength, nanosecond lifetime) and Raman scattering
(very weak, about :math:`10^{-6}` of elastic scattering) carry molecular
information and are used in spectroscopy and guided surgery.

**Therapeutic effects.** At high power, absorbed light changes the tissue.
Depending on irradiance and exposure time, the effect is photochemical
(photodynamic therapy), thermal (coagulation, laser-induced thermotherapy),
photoablative or plasma-induced (ophthalmic surgery).

.. fr::

   Retenir les quatre phénomènes : **réflexion** à la surface,
   **absorption** (énergie cédée aux molécules, convertie en chaleur ou en
   fluorescence), **diffusion** élastique (changement de direction sans perte
   d'énergie) et, à forte puissance, **effets thérapeutiques**
   (photochimiques, thermiques, ablatifs).

Optical properties: definitions
-------------------------------

Tissue is described as a random medium characterised by a few coefficients,
expressed per unit length (usually :math:`\text{cm}^{-1}` or
:math:`\text{mm}^{-1}`).

.. list-table::
   :header-rows: 1
   :widths: 20 45 35

   * - Symbol
     - Definition
     - Typical value in soft tissue (NIR)
   * - :math:`\mu_a`
     - Absorption coefficient: probability of absorption per unit length.
     - 0.01 to 1 :math:`\text{cm}^{-1}`
   * - :math:`\mu_s`
     - Scattering coefficient: probability of scattering per unit length.
     - 50 to 500 :math:`\text{cm}^{-1}`
   * - :math:`g`
     - Anisotropy: mean cosine of the scattering angle.
     - 0.8 to 0.95
   * - :math:`\mu_s' = \mu_s(1-g)`
     - Reduced scattering coefficient.
     - 5 to 30 :math:`\text{cm}^{-1}`
   * - :math:`\mu_t = \mu_a + \mu_s`
     - Total attenuation (extinction) coefficient.
     -
   * - :math:`a = \mu_s / \mu_t`
     - Single-scattering albedo.
     - > 0.99
   * - :math:`n`
     - Refractive index.
     - 1.33 to 1.45

Each coefficient defines a characteristic length:

- the **scattering mean free path** :math:`\ell_s = 1/\mu_s \approx
  0.02` to :math:`0.2` mm, the mean distance between two scattering events;
- the **transport mean free path** :math:`\ell^* = 1/(\mu_a + \mu_s')
  \approx 1` mm, the distance after which the photon has "forgotten" its
  initial direction;
- the **absorption length** :math:`\ell_a = 1/\mu_a \approx 1` to
  :math:`100` cm in the near infrared.

Since :math:`\ell_s \ll \ell^* \ll \ell_a`, a photon is scattered many times
before being absorbed: tissue is a **highly scattering, weakly absorbing**
medium in the near infrared.

.. fr:: Ordres de grandeur à retenir

   Dans le proche infrarouge, pour un tissu mou : :math:`\mu_a \approx 0.1`
   :math:`\text{cm}^{-1}`, :math:`\mu_s \approx 100` :math:`\text{cm}^{-1}`,
   :math:`g \approx 0.9`, donc :math:`\mu_s' \approx 10`
   :math:`\text{cm}^{-1}`. Un photon est diffusé environ **1000 fois** avant
   d'être absorbé.

Ballistic and diffuse regimes
-----------------------------

The intensity of photons that have **never been scattered nor absorbed**
(ballistic photons) decreases as

.. math::

   I_\text{ball}(z) = I_0\, e^{-\mu_t z}.

With :math:`\mu_t \approx 100\ \text{cm}^{-1}`, only :math:`e^{-10}
\approx 5\times 10^{-5}` of the photons are still ballistic after 1 mm.
Deeper, light is **diffuse**: it has been scattered many times and its
direction is random. Its fluence decreases more slowly, with the effective
attenuation coefficient introduced in :doc:`04_rte_diffusion`:

.. math::

   \Phi(z) \propto e^{-\mu_\text{eff} z}, \qquad
   \mu_\text{eff} = \sqrt{3 \mu_a (\mu_a + \mu_s')}.

.. figure:: ../figures/cm01_attenuation.png
   :width: 70%

   Attenuation of ballistic light (blue) and diffuse light (orange) in a
   typical soft tissue, compared with absorption alone (dashed). Ballistic
   photons are lost after about 1 mm, diffuse light reaches several
   centimetres.

These two regimes define two families of techniques:

- **Ballistic / quasi-ballistic regime** (depth below about 1 mm): high
  resolution imaging, using photons that keep their direction. Examples:
  confocal and multiphoton microscopy, OCT, dermoscopy.
- **Diffuse regime** (depth from a few millimetres to a few centimetres):
  low resolution, but sensitivity to deep absorption. Examples: pulse
  oximetry, near-infrared spectroscopy (NIRS), diffuse optical tomography
  (DOT), photodynamic therapy dosimetry.

Between the two, the **mesoscopic regime** (photoacoustics, spatial
frequency domain imaging) uses specific strategies to get good resolution
at a few millimetres depth.

The therapeutic window
----------------------

The depth reached by light depends strongly on wavelength, because the main
absorbers of tissue have very different spectra:

- **hemoglobin** absorbs strongly below about 600 nm (Soret band around
  415 nm, Q bands around 540 and 576 nm);
- **water** absorbs strongly above about 950 nm (peaks at 970, 1450 and
  1940 nm);
- **melanin** absorbs in the whole visible range, decreasing with
  wavelength;
- **scattering** also decreases with wavelength.

Between about **650 and 950 nm**, all these absorptions are low: this is the
**therapeutic window**, or **optical window**, of tissue. Light can travel
several centimetres there, which is why pulse oximeters, NIRS systems and
photodynamic therapy use red or near-infrared light. A second window (NIR-II,
1000 to 1350 nm) is used in fluorescence imaging, where scattering is
lower.

.. figure:: ../figures/cm01_therapeutic_window.png
   :width: 70%

   Top: absorption coefficients of the main tissue chromophores (whole blood
   with 150 g/L of hemoglobin, data compiled by S. Prahl; pure water, Hale and
   Querry; interior of a melanosome, power law from Jacques 2013). Bottom:
   penetration depth :math:`\delta = 1/\mu_\text{eff}` of diffuse light in
   a generic soft tissue. It is largest between 650 and 950 nm (green band),
   where it reaches several millimetres.

.. fr::

   La **fenêtre thérapeutique** (650 à 950 nm environ) se situe entre la
   forte absorption de l'hémoglobine aux courtes longueurs d'onde et celle
   de l'eau aux grandes longueurs d'onde. C'est là que la lumière pénètre le
   plus profondément dans les tissus.

Applications
------------

.. list-table::
   :header-rows: 1
   :widths: 30 40 30

   * - Application
     - Principle
     - Lecture
   * - Pulse oximetry
     - Absorption of blood at two wavelengths, pulsatile signal
     - CM2, TD1
   * - Near-infrared spectroscopy (NIRS, fNIRS)
     - Changes in diffuse light attenuation due to hemoglobin
     - CM7
   * - Diffuse optical tomography
     - Reconstruction of :math:`\mu_a` and :math:`\mu_s'` maps
     - CM7
   * - Diffuse reflectance spectroscopy
     - Measurement of :math:`\mu_a(\lambda)` and :math:`\mu_s'(\lambda)`
     - CM6
   * - Laser speckle contrast imaging
     - Blurring of speckle by moving red blood cells
     - CM8, TP4
   * - Optical coherence tomography
     - Low-coherence interferometry, depth-resolved reflectivity
     - CM9, TP4
   * - Photoacoustic imaging
     - Ultrasound emitted by absorbed light pulses
     - CM10
   * - Photodynamic therapy, laser surgery
     - Light dose delivered to a target volume
     - CM5, CM10

Course roadmap
--------------

1. **Optical properties** (CM2, CM3): what are :math:`\mu_a`,
   :math:`\mu_s` and :math:`g`, and where do they come from?
2. **Propagation models** (CM4, CM5, CM6): how does light travel in tissue,
   and how do we measure optical properties?
3. **Imaging** (CM7 to CM10): how do we form images in the incoherent and
   coherent cases, and what limits their resolution?

Self-assessment questions
-------------------------

1. Why is X-ray imaging possible through the whole body while visible light
   does not cross a hand?
2. Give the order of magnitude of :math:`\ell_s`, :math:`\ell^*` and
   :math:`\ell_a` in soft tissue at 800 nm. What does their ratio tell you?
3. Why do pulse oximeters use red and infrared light rather than green
   light, although hemoglobin absorbs much more in the green?

.. solution::

   1. X-ray photons interact weakly with soft tissue (attenuation coefficient
      of the order of :math:`0.2\ \text{cm}^{-1}` at 60 keV) and are mostly
      not scattered over short distances. Visible light is scattered with
      :math:`\mu_s \approx 100\ \text{cm}^{-1}` and strongly absorbed by
      blood: no ballistic photon crosses a few centimetres.
   2. :math:`\ell_s \approx 0.1` mm, :math:`\ell^* \approx 1` mm,
      :math:`\ell_a \approx 10` cm. A photon is scattered of the order of
      :math:`\ell_a/\ell_s \approx 1000` times before being absorbed: light
      in tissue is diffuse.
   3. In the green, hemoglobin absorbs so much that light does not reach the
      pulsating arteries and does not come back to the detector through a
      finger. Red and near-infrared light cross several centimetres of
      tissue, and the difference between oxy- and deoxyhemoglobin is large
      in the red.
