Tutorial · Monte Carlo simulation with MCX
==========================================

.. admonition:: Learning objectives
   :class: objectives

   - Choose the parameters of a Monte Carlo simulation correctly.
   - Run a simple simulation (layer model) with MCX Cloud.
   - Process the results in MATLAB and study the influence of the
     simulation parameters.

**Prerequisites**: a computer with MATLAB, a stable internet connection and
basic MATLAB programming skills.

1. Getting started with MCX
---------------------------

Presentation
~~~~~~~~~~~~

Monte Carlo (MC) methods are statistical algorithms well suited to the
simulation of complex systems. Unlike model-based methods that solve a set
of differential equations, they estimate a probability distribution from a
large number of independent random trials. Since they need no explicit
analytical model of the system, they are popular in particle physics,
finance and computer graphics.

Photon migration in turbid media is one of these fields, in particular for
bio-optical imaging (functional brain imaging, small animal imaging). MC
handles arbitrary media, including weakly scattering ones, and is used as a
reference where the radiative transfer equation cannot easily be solved in
complex heterogeneous tissues (after Q. Fang and D. A. Boas, *Opt. Express*
17, 20178, 2009).

This tutorial uses **Monte Carlo eXtreme** (MCX), a GPU-accelerated photon
transport simulator developed by Q. Fang's team and freely available at
`mcx.space <http://mcx.space/>`_. It runs on CPU or GPU and can be driven
from MATLAB or Python. So that everyone has the same resources, we use the
**cloud** version: `MCX Cloud <http://mcx.space/cloud/>`_.

MCX Cloud
~~~~~~~~~

The web interface has several tabs:

- **Browse**: search for an existing simulation (for example ``colin27``,
  the "Colin 27" brain atlas);
- **Create**: define the simulation parameters (used throughout this
  tutorial);
- **JSON**: enter the parameters as a ``.json`` file (expert mode); the
  generated file can be downloaded with *Download input*;
- **Preview**: 3D preview of the volume, sources and detectors; the results
  are downloaded from this tab after the simulation;
- **Run**: launch the simulation on the remote server;
- **Share** and **Link**: share a configuration;
- **Schema**: edit the volume from a ``.json`` file (expert mode);
- **Reset**: restore the default settings;
- **Options**: change how the parameters are entered.

Preliminary steps:

1. In the **Options** tab, select "Show optional properties (with
   checkbox)".
2. Download the JSONLab toolbox:
   https://github.com/fangq/jsonlab/archive/refs/heads/master.zip
3. In your personal space, create a folder ``TD_MonteCarlo``.
4. Unzip the archive into this folder: a ``jsonlab`` folder should appear.

Processing the results
~~~~~~~~~~~~~~~~~~~~~~

1. Launch MATLAB, with ``TD_MonteCarlo`` as the current folder.
2. Create a ``main.m`` file starting with:

   .. code-block:: matlab

      clear all
      close all
      clc
      addpath('./jsonlab')

3. A ``.json`` file is loaded with:

   .. code-block:: matlab

      params = loadjson('./myfile.json');

2. Simple simulation (layer)
----------------------------

In MCX Cloud, the **Create** tab has five sub-tabs: Shapes, Session,
Forward, Optode, Domain.

Domain
   Size of the enclosing volume (a rectangular box), by default
   60 × 60 × 60 voxels. The Cloud version is limited to 300 × 300 × 300.
   Check *Voxel Size* to set the size of a voxel side in mm (1 mm by
   default). Keep the origin at [0, 0, 0].

Shapes
   Simple volume shapes that build the geometry. Here, a homogeneous medium:
   keep the default grid and set its size to that of the domain. The *Tag*
   field associates the shape with a set of optical properties (here, 1).
   Look at the examples *skinvessel* (cylindrical vessel) and *sphshells*
   (layers with a small sphere) in the Browse tab to see how several shapes
   are declared.

Media
   At the bottom of the Domain tab. Each row gives the four optical
   properties of a medium: absorption, scattering, anisotropy and refractive
   index. The first row is the surrounding medium (*background*), often air
   (:math:`\mu_a = 0`, :math:`\mu_s = 0`, :math:`g = 1`, :math:`n = 1`). The
   medium of tag 1 is therefore described on the second row.

Optode
   Type of source: here a directional point source (*pencil*), with a
   position (X, Y, Z) and a direction. Detectors can also be defined; the
   parameters of the photons that reach them are recorded.

Forward
   MCX simulates time-resolved photon migration: set the start time, the end
   time and the time gate width (in seconds). The total simulated time must
   be long enough for the simulation to be valid.

Session
   Number of photons, physical effects taken into account (reflection at
   interfaces, specular reflection, etc.) and outputs (fluence, detected
   photons, file format, data type).

Many other options are documented on the MCXLAB page of the MCX wiki.

3. Point spread function of the skin
------------------------------------

The **point spread function** (PSF) is the response of an imaging system to
a point source. We look for the PSF of the skin at 555 nm by Monte Carlo
simulation. The skin is modelled as a homogeneous medium with
:math:`g = 0`, :math:`n = 1.45`, :math:`\mu_a = 0.03374` mm⁻¹ and
:math:`\mu_s = 4.66811` mm⁻¹.

a. Result processing code
~~~~~~~~~~~~~~~~~~~~~~~~~

1. Enter the parameters in MCX Cloud.
2. In the **Session** tab: *Save Fluence* = true, *Do normalization* = true,
   *Do reflection* = true, *Do specular reflection* = true, *Output file
   format* = mc2, *Output data type* = f (fluence).
3. Run the simulation (**Run** tab).
4. Download the results (*Download output* in the **Preview** tab).
5. Load the downloaded ``.json`` file in MATLAB and display the fluence.

b. Influence of the number of photons
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use a simulation time long enough (see c).

.. list-table::
   :stub-columns: 1

   * - Number of photons
     - 10²
     - 10³
     - 10⁵
     - 10⁶
     - 10⁸

- Run 10 simulations for each number of photons.
- Compute the mean and the standard deviation of the fluence over the 10
  simulations of each case.
- Plot the mean and the standard deviation as functions of the number of
  photons. What do you conclude?

c. Influence of the simulation time
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :stub-columns: 1

   * - Simulation time *T* (s)
     - 10⁻¹²
     - 10⁻¹¹
     - 10⁻¹⁰
     - 10⁻⁹
     - 10⁻⁸
     - 10⁻⁷

- What do you observe on the fluence? Why?
- What is the shortest simulation time to use? Check that it is of the order
  of :math:`T \approx d/c`, with :math:`c = 3 \times 10^8` m/s and :math:`d`
  the largest distance in the volume (in m).

d. Influence of the size of the volume
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

With a correct number of photons and simulation time, run the simulation for
each of the following volumes:

- 300 × 300 × 60 mm³;
- 150 × 150 × 30 mm³;
- 75 × 75 × 15 mm³;
- 30 × 30 × 6 mm³.

.. note::

   The number of voxels must be an integer (what would half a voxel be?):
   change the size of a voxel in mm between the simulations.

- What do you notice on the last simulation?
- What relationship can you deduce between the size of the domain and the
  mean free path :math:`l_t = 1/(\mu_a + \mu_s)`?

e. Influence of the anisotropy
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :stub-columns: 1

   * - Anisotropy factor *g*
     - 0.0
     - 0.5
     - 0.8

- Display the fluence volume in log₁₀ scale. What do you notice? Confirm it
  by plotting the fluence profile as a function of depth.
- Run a simulation with :math:`g = -0.8`. What do you notice? Using the plot
  of the Henyey-Greenstein phase function (see
  :doc:`../cm/01_radiative_transfer`), what can you conclude about the MCX
  software?

References
----------

1. Q\. Fang and D. A. Boas, "Monte Carlo simulation of photon migration in 3D
   turbid media accelerated by graphics processing units", *Opt. Express*
   17(22), 20178-20190 (2009).
