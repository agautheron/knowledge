Resources
=========

.. note::

   Resources selected while building the course (December 2026). The links
   and the code licences (GPL for MCX and Toast++, MIT for miepython) should
   be checked again before distribution to the students.

Lecture slides
--------------

Slides of the lectures (Slidev, in English), with the references cited at the
bottom of each slide:
`CM1 <slides/cm01/index.html>`__ ·
`CM2 <slides/cm02/index.html>`__ ·
`CM3 <slides/cm03/index.html>`__ ·
`CM4 <slides/cm04/index.html>`__ ·
`CM5 <slides/cm05/index.html>`__.
Arrow keys or space to navigate, ``o`` for the overview, ``f`` for full
screen. The sources (``biomedical_optics/slides/cmXX.md``) are built with
``make slides``.

Textbooks
---------

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Reference
     - Use in the course
   * - L. V. Wang, H.-I. Wu, *Biomedical Optics: Principles and Imaging*,
       Wiley, 2007 (ISBN 978-0-471-74304-0)
     - Main textbook: photon transport, Mie, Monte Carlo, diffusion, OCT,
       diffuse imaging. End-of-chapter problems for the TD.
   * - I. J. Bigio, S. Fantini, *Quantitative Biomedical Optics*, Cambridge,
       2016 (ISBN 978-0-521-87656-8)
     - Alternative textbook, strong on spectroscopy.
   * - A. J. Welch, M. J. C. van Gemert (eds.), *Optical-Thermal Response of
       Laser-Irradiated Tissue*
     - Reference chapter on Monte Carlo by S. Jacques
       (`OMLC <https://omlc.org/software/mc/>`__).

Articles and data
-----------------

- S. L. Jacques, "Optical properties of biological tissues: a review",
  *Phys. Med. Biol.* 58, R37 (2013),
  `PubMed <https://pubmed.ncbi.nlm.nih.gov/23666068/>`__;
  `associated data <https://omlc.org/news/dec14/Jacques_PMB2013/index.html>`__.
- S. Prahl, tabulated molar extinction coefficients of hemoglobin,
  `OMLC <https://omlc.org/spectra/hemoglobin/>`__.
- G. M. Hale, M. R. Querry, "Optical constants of water in the 200-nm to
  200-µm wavelength region", *Appl. Opt.* 12, 555 (1973),
  `OMLC <https://omlc.org/spectra/water/abs/index.html>`__. The hemoglobin
  and water spectra used in the figures are in
  ``biomedical_optics/figures/data/``, transcribed from the
  ``GetExtinctions.m`` function of Homer3 (BSD licence).
- Measurement of tissue optical properties in a wide spectral range,
  *Biomed. Opt. Express* (2023),
  `PMC9841994 <https://pmc.ncbi.nlm.nih.gov/articles/PMC9841994>`__.
- In vivo optical properties and fluence in photodynamic therapy,
  `PMC3321368 <https://pmc.ncbi.nlm.nih.gov/articles/PMC3321368>`__.
- L. Wang, S. L. Jacques, *Monte Carlo Modeling of Light Transport in
  Multi-layered Tissues in Standard C* (MCML manual),
  `PDF <https://www.its.caltech.edu/~coil/mcr5/Mcman.pdf>`__.
- Clinical applications of laser speckle contrast imaging: a review,
  *J. Biomed. Opt.* (2019),
  `PMC6983474 <https://pmc.ncbi.nlm.nih.gov/articles/PMC6983474>`__.

Fourier optics
--------------

- Fourier optics: basic concepts,
  `arXiv:1802.07161 <https://arxiv.org/pdf/1802.07161>`__.
- MIT OCW 2.71 *Optics*, lecture on coherence,
  `PDF <https://www.ocw.mit.edu/courses/2-71-optics-spring-2009/478453f8383413aa710193f750a85ec0_W-7gI87IG1A.pdf>`__.
- G. Zheng, *Fourier Ptychographic Imaging: A MATLAB tutorial*, chapter 1.
- D. Voelz, *Computational Fourier Optics: a MATLAB tutorial*, SPIE.

Software
--------

.. list-table::
   :header-rows: 1
   :widths: 25 55 20

   * - Tool
     - Content
     - Used in
   * - `miepython <https://miepython.readthedocs.io/>`__
     - Pure Python Mie solver (efficiencies, anisotropy, phase functions).
     - TD2, CM3
   * - `mc321.c <https://omlc.org/news/dec98/mc321/intro.html>`__,
       `tiny_mc.c, mcxyz.c <https://omlc.org/software/mc/>`__
     - Minimal Monte Carlo codes (Jacques, Prahl).
     - TP1
   * - `MCX Cloud <https://mcx.space/cloud>`__
     - MCX in a web browser, on cloud GPUs: no installation and no local GPU
       needed. Inputs are JSON files, outputs JNIfTI files.
     - TP2
   * - `MCX / pmcx <https://github.com/fangq/mcx>`__
     - GPU Monte Carlo (local use requires an NVIDIA GPU); Python (pmcx) and
       MATLAB (MCXLAB) interfaces.
     - TP2 (via MCX Cloud)
   * - `MCmatlab <https://gitlab.gbar.dtu.dk/biophotonics/MCmatlab>`__
     - 3D Monte Carlo solver integrated in MATLAB.
     - Alternative to MCX
   * - `jdata <https://pypi.org/project/jdata/>`__,
       `JSONLab <https://neurojson.org/download/jsonlab>`__
     - Readers for the JNIfTI files produced by MCX (Python, MATLAB).
     - TP2
   * - `Toast++ <https://sourceforge.net/projects/toastpp/>`__
     - Finite-element diffuse optical tomography.
     - CM6
   * - `Homer3 <https://github.com/BUNPC/Homer3>`__
     - fNIRS data analysis (MATLAB).
     - CM6
   * - `PyLSCI <https://github.com/pkeilbach/pylsci>`__
     - Laser speckle contrast imaging in Python.
     - CM7
   * - `softOCT <https://arxiv.org/pdf/2501.04522>`__
     - OCT tutorial and Python package.
     - CM8

Comparable courses
------------------

- Université de Strasbourg, *Optique biomédicale* (Master Photonique).
- Université de Lorraine, UE 833 *Imageries biophotoniques et interactions
  lumière-tissus* and UE 835 *Lumière sur le vivant*.
- EPFL BIOENG-445 *Biomedical optics*.
- Boston University BE/EC 555, Caltech MedE/EE/BE 168, UBC PHYS 543,
  Vanderbilt BME 4100.
