.. _home:

Knowledge Hub
=================

.. toctree::
   :hidden:
   :caption: Cours disponibles

   Accueil <self>
   biomedical_optics/index
   Radiative Transfer <transfert_radiatif/index>

.. toctree::
   :hidden:
   :caption: Matériel & Systèmes

   verilog_fpga/index
   clara_agx/index

.. toctree::
   :hidden:
   :caption: Annexes

   solutions

.. raw:: html

   <div class="course-grid">

     <a class="course-card" href="biomedical_optics/index.html">
       <div class="course-card__header course-card__header--bo">
         <span class="course-card__badge">Optique biomédicale</span>
       </div>
       <div class="course-card__body">
         <h2 class="course-card__title">Biomedical Optics</h2>
         <p class="course-card__desc">
           UE POL2068M, Master Ingénierie de la santé. Propriétés optiques
           des tissus, propagation de la lumière, imagerie cohérente et
           non cohérente. Cours bilingue anglais / français.
         </p>
         <ul class="course-card__topics">
           <li>Absorption, diffusion, Beer-Lambert, Mie</li>
           <li>Transfert radiatif, diffusion, Monte Carlo</li>
           <li>PSF / OTF, speckle, OCT, imagerie diffuse</li>
         </ul>
         <span class="course-card__cta">Accéder au cours →</span>
       </div>
     </a>

     <a class="course-card" href="transfert_radiatif/index.html">
       <div class="course-card__header course-card__header--rt">
         <span class="course-card__badge">Physique</span>
       </div>
       <div class="course-card__body">
         <h2 class="course-card__title">Radiative Transfer</h2>
         <p class="course-card__desc">
           Équation du transfert radiatif et ses méthodes de résolution
           dans les tissus : approximation de la diffusion et ordonnées
           discrètes, sans puis avec fluorescence.
         </p>
         <ul class="course-card__topics">
           <li>Fondements : ETR et couple d'ETR de fluorescence</li>
           <li>Diffusion : dipôles 1D / 2D, méthode de Kienle</li>
           <li>Résolution exacte : méthode DOM 1D</li>
         </ul>
         <span class="course-card__cta">Accéder au cours →</span>
       </div>
     </a>

     <a class="course-card" href="verilog_fpga/index.html">
       <div class="course-card__header course-card__header--fpga">
         <span class="course-card__badge">FPGA / HDL</span>
       </div>
       <div class="course-card__body">
         <h2 class="course-card__title">Verilog &amp; FPGA</h2>
         <p class="course-card__desc">
           Initiation au langage Verilog sur carte Nexys 4 DDR (Artix-7).
           Diviseur de fréquence piloté par un signal d'entrée analogique :
           XADC, détection de front montant, compteur ÷ 16.
         </p>
         <ul class="course-card__topics">
           <li>Syntaxe Verilog — modules, types, opérateurs</li>
           <li>XADC, comparateur numérique, edge detector</li>
           <li>Diviseur 20 MHz → 1,25 MHz — testbench</li>
         </ul>
         <span class="course-card__cta">Accéder au cours →</span>
       </div>
     </a>

     <a class="course-card" href="clara_agx/index.html">
       <div class="course-card__header course-card__header--nvidia">
         <span class="course-card__badge">NVIDIA / Embarqué</span>
       </div>
       <div class="course-card__body">
         <h2 class="course-card__title">NVIDIA Clara AGX</h2>
         <p class="course-card__desc">
           Mise à jour et flash de la plateforme Clara AGX Developer Kit
           (Jetson AGX Xavier + RTX 6000) via NVIDIA SDK Manager depuis
           Windows avec VirtualBox.
         </p>
         <ul class="course-card__topics">
           <li>Configuration VirtualBox + USB 3.0 passthrough</li>
           <li>Flash Holopack via SDK Manager</li>
           <li>Basculement iGPU / dGPU (RTX 6000)</li>
         </ul>
         <span class="course-card__cta">Accéder au guide →</span>
       </div>
     </a>

   </div>