TP3 · 3D heterogeneous Monte Carlo (3 h)
========================================

.. note::

   **Status: outline.** The detailed content of this session has not been
   written yet. The outline below is the plan to follow.

.. fr:: Objectifs de la séance

   - Utiliser un code de Monte Carlo 3D (MCmatlab ou MCX/pmcx).
   - Simuler une hétérogénéité (tumeur, vaisseau) dans un tissu.
   - Étudier la sensibilité d'une mesure de réflectance à la profondeur de l'inclusion.

Planned outline
---------------

1. **Setup**

   - Voxelised geometry, tissue palette, source and detector definitions.

2. **Blood vessel in skin**

   - Fluence and absorbed energy maps at 532 and 800 nm; implications for
     laser treatment of vascular lesions.

3. **Tumour in breast tissue**

   - Contrast in diffuse reflectance as a function of depth and absorption
     contrast; link to DOT (CM7).

4. **Discussion**

   - Choice of MCmatlab (CPU) or MCX (NVIDIA GPU) depending on the available
     computers.

Resources
---------

- MCmatlab (DTU).
- MCX / pmcx (Q. Fang).
- mcxyz.c (Jacques).
