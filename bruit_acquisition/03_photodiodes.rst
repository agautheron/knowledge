3 · Photodiode et amplificateur transimpédance
==============================================

.. admonition:: Objectifs
   :class: objectives

   - Établir le bilan de bruit d'une photodiode suivie d'un amplificateur
     transimpédance.
   - Identifier le régime dominant (grenaille, Johnson, amplificateur) et
     choisir la résistance de contre-réaction.
   - Calculer la NEP et le bruit intégré sur une bande passante.
   - Interpréter une densité spectrale de bruit et une déviation d'Allan
     pour choisir un temps d'intégration.

Le montage
----------

Une photodiode délivre un courant proportionnel à la puissance reçue,
:math:`I_{ph} = \mathcal{R}\,P`, avec une sensibilité

.. math::

   \mathcal{R} = \eta\,\frac{q\lambda}{hc}
   \approx \eta\,\frac{\lambda\ [\mu\text{m}]}{1.24}\ \text{A/W}.

Pour convertir ce courant en tension, on utilise presque toujours un
**amplificateur transimpédance** (TIA) : un amplificateur opérationnel dont
la contre-réaction est une résistance :math:`R_f`, en parallèle avec une
petite capacité :math:`C_f` qui assure la stabilité. La photodiode est
maintenue à tension nulle (mode photovoltaïque) ou polarisée en inverse
(mode photoconducteur, plus rapide mais avec un courant d'obscurité plus
élevé). La tension de sortie vaut :math:`V = -R_f\,I_{ph}`.

.. figure:: figures/bru_tia_schema.png
   :width: 75%
   :align: center

   Photodiode (capacité :math:`C_d`) suivie d'un amplificateur
   transimpédance. Les sources de bruit sont indiquées en rouge : bruit de
   grenaille du photocourant :math:`i_{sh}`, bruit thermique de la
   résistance :math:`i_{R_f}`, bruits de tension :math:`e_n` et de
   courant :math:`i_n` de l'amplificateur.

Les sources de bruit
--------------------

On ramène tous les bruits **en courant à l'entrée**, en
:math:`\text{A}/\sqrt{\text{Hz}}`, pour les comparer directement au
photocourant.

**Bruit de grenaille.** C'est la version « courant » du bruit de photons
(:doc:`01_modele`). Il concerne le photocourant et le courant
d'obscurité :

.. math::

   i_{sh} = \sqrt{2q\,(I_{ph} + I_d)} .

**Bruit de Johnson de la résistance.** Toute résistance à la température
:math:`T` produit un bruit thermique :

.. math::

   i_{R_f} = \sqrt{\frac{4k_BT}{R_f}}
   \approx \frac{0.13\ \text{pA}/\sqrt{\text{Hz}}}{\sqrt{R_f/1\ \text{M}\Omega}} .

Le signal croît comme :math:`R_f` mais ce bruit (ramené en entrée)
décroît comme :math:`1/\sqrt{R_f}` : **une grande résistance est toujours
favorable au rapport signal sur bruit**, au prix de la bande passante et
de la plage de mesure.

**Bruit de courant de l'amplificateur.** :math:`i_n` s'ajoute
directement au photocourant. Il est très faible pour un amplificateur à
entrée JFET ou CMOS (quelques fA/√Hz), plus élevé pour une entrée
bipolaire.

**Bruit de tension de l'amplificateur.** :math:`e_n` apparaît aux bornes
de l'impédance d'entrée, formée de :math:`R_f` et de la capacité totale
:math:`C_d + C_{\text{in}}`. Ramené en courant :

.. math::

   i_{e_n}(f) = e_n\,\left|\frac{1}{R_f} + j\,2\pi f\,(C_d+C_{\text{in}})\right| .

Négligeable à basse fréquence, ce terme **croît avec la fréquence** : c'est
le « bruit en :math:`e_n C` », qui domine aux hautes fréquences, d'autant
plus que la photodiode est grande (capacité élevée).

**Bruit en** :math:`1/f`. Aux basses fréquences, l'amplificateur et la
photodiode présentent un bruit dont la densité de puissance croît comme
:math:`1/f`. On le caractérise par sa **fréquence de coin**, où il égale
le bruit blanc.

Le bruit total en entrée est la somme quadratique :

.. math::

   i_{\text{tot}}^2(f) = 2q(I_{ph}+I_d) + \frac{4k_BT}{R_f} + i_n^2
   + i_{e_n}^2(f) + i_{1/f}^2(f) .

.. figure:: figures/bru_tia_psd.png
   :width: 85%
   :align: center

   Densité spectrale de bruit ramenée en courant d'entrée pour
   :math:`R_f = 1` MΩ, :math:`C_d = 50` pF, :math:`e_n = 5\
   \text{nV}/\sqrt{\text{Hz}}` et :math:`I_{ph} = 100` nA. Le bruit de
   grenaille domine de 30 Hz à 100 kHz ; en dessous, le bruit en
   :math:`1/f` ; au-dessus, le bruit en :math:`e_n C`. La courbe en
   pointillés tient compte de la bande passante de l'amplificateur, qui
   coupe la remontée.

Quand est-on limité par le bruit de photons ?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Le bruit de grenaille domine le bruit de Johnson si
:math:`2qI_{ph} > 4k_BT/R_f`, soit

.. math::

   R_f\,I_{ph} > \frac{2k_BT}{q} \approx 50\ \text{mV} .

La règle est simple : **si la tension de sortie dépasse 50 mV, le bruit
de la résistance est négligeable devant celui des photons** (dans la
bande où :math:`e_n C` reste faible). Un montage bien conçu travaille avec
quelques volts en sortie.

Bande passante
~~~~~~~~~~~~~~

Une grande résistance réduit la bande passante. La fréquence de coupure du
TIA est limitée par la contre-réaction, :math:`f_c = 1/(2\pi R_f C_f)`, et
par la stabilité de l'amplificateur, dont le produit gain-bande vaut
:math:`\text{GBW}` :

.. math::

   f_{-3\,\text{dB}} \approx \sqrt{\frac{\text{GBW}}{2\pi R_f\,(C_d + C_{\text{in}})}} .

Avec :math:`\text{GBW} = 10` MHz, :math:`R_f = 1` MΩ et :math:`C_d =
50` pF, on obtient 180 kHz. Diminuer la capacité (photodiode plus petite,
polarisation inverse) augmente à la fois la bande passante et réduit le
bruit en :math:`e_n C`.

Puissance équivalente de bruit
------------------------------

La **NEP** (*noise equivalent power*) est la puissance optique qui donne
un rapport signal sur bruit de 1 dans une bande de 1 Hz :

.. math::

   \text{NEP} = \frac{i_{\text{tot}}}{\mathcal{R}}
   \quad (\text{W}/\sqrt{\text{Hz}}),
   \qquad
   P_{\min} = \text{NEP}\,\sqrt{\Delta f} .

La NEP des fiches techniques est mesurée **dans l'obscurité** : elle
n'inclut pas le bruit de grenaille du signal lui-même, et ne caractérise
que le plancher de bruit du détecteur.

Bruit intégré
~~~~~~~~~~~~~

Le bruit rms mesuré par un voltmètre ou un oscilloscope est l'intégrale de
la densité spectrale sur la bande passante utile :

.. math::

   \sigma_I = \sqrt{\int_{f_1}^{f_2} i_{\text{tot}}^2(f)\,\mathrm{d}f} .

La borne basse :math:`f_1` vaut environ :math:`1/T`, où :math:`T` est la
durée de la mesure. Si le bruit en :math:`1/f` domine, l'intégrale vaut
:math:`\sqrt{A\ln(f_2/f_1)}` : le bruit augmente lentement, mais sans
limite, avec la durée de la mesure. Le moyennage ne sert plus à rien.

La détection synchrone
~~~~~~~~~~~~~~~~~~~~~~

Pour échapper au bruit en :math:`1/f` et aux dérives, on **module** la
source (hacheur mécanique, modulation électrique d'une diode) à une
fréquence :math:`f_m` située dans la zone de bruit blanc, puis on démodule
avec une **détection synchrone** (*lock-in*). Le signal est mesuré dans une
bande étroite :math:`\Delta f = 1/(4\tau_{\text{lock-in}})` (pour un
filtre du premier ordre de constante de temps :math:`\tau_{\text{lock-in}}`)
centrée sur :math:`f_m`, là où seul le bruit blanc subsiste.

La déviation d'Allan
--------------------

La densité spectrale décrit le bruit en fréquence ; la **variance
d'Allan** le décrit en fonction du temps d'intégration, ce qui répond
directement à la question pratique : **combien de temps faut-il
moyenner ?**

On découpe l'enregistrement en tranches de durée :math:`\tau`, on calcule
la moyenne :math:`\bar y_k` de chaque tranche, puis

.. math::

   \sigma_A^2(\tau) = \frac12\,\big\langle(\bar y_{k+1} - \bar y_k)^2\big\rangle .

Contrairement à la variance classique, qui diverge en présence de dérive,
la variance d'Allan ne compare que des tranches successives. Sa pente,
en échelles logarithmiques, identifie le type de bruit :

.. list-table::
   :header-rows: 1
   :widths: 40 30 30

   * - Type de bruit
     - Densité :math:`S(f)`
     - :math:`\sigma_A(\tau)`
   * - Blanc
     - constante
     - :math:`\tau^{-1/2}`
   * - En :math:`1/f` (scintillation)
     - :math:`1/f`
     - constante
   * - Marche aléatoire
     - :math:`1/f^2`
     - :math:`\tau^{+1/2}`
   * - Dérive linéaire
     -
     - :math:`\tau^{+1}`

.. figure:: figures/bru_allan.png
   :width: 85%
   :align: center

   Déviation d'Allan d'un signal comportant un bruit blanc et une dérive
   linéaire. Le bruit diminue d'abord en :math:`\tau^{-1/2}` (moyennage du
   bruit blanc), puis remonte en :math:`\tau^{+1}` (dérive). Le minimum,
   atteint vers :math:`\tau_{\text{opt}} \approx 2` s, est le meilleur
   temps d'intégration : moyenner plus longtemps dégrade la mesure.

Au-delà de :math:`\tau_{\text{opt}}`, il faut **recalibrer** : mesurer
périodiquement une référence (le zéro, un étalon) et soustraire, ou
alterner signal et référence plus vite que :math:`\tau_{\text{opt}}`. C'est
exactement ce que fait la détection synchrone, à une fréquence beaucoup
plus élevée.

Exercices
---------

Exercice 3.1 · Choix de la résistance
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Une photodiode silicium (:math:`\mathcal{R} = 0.4` A/W à 650 nm) reçoit
:math:`1\ \mu\text{W}`. Elle est suivie d'un TIA.

1. Calculer le photocourant et le bruit de grenaille.
2. Pour :math:`R_f = 10` kΩ, puis 1 MΩ, calculer la tension de sortie et
   le bruit de Johnson ramené en entrée. Quel bruit domine ?
3. L'alimentation est de ±15 V. Quelle est la plus grande résistance
   utilisable ?

.. solution::

   1. :math:`I_{ph} = 0.4\ \mu\text{A}`,
      :math:`i_{sh} = \sqrt{2 \times 1.6\times10^{-19} \times 4\times10^{-7}}
      = 0.36\ \text{pA}/\sqrt{\text{Hz}}`.
   2. Pour 10 kΩ : 4 mV en sortie, :math:`i_{R_f} = 1.28\
      \text{pA}/\sqrt{\text{Hz}}` ; le bruit de Johnson domine
      (4 mV < 50 mV). Pour 1 MΩ : 0.4 V, :math:`0.13\
      \text{pA}/\sqrt{\text{Hz}}` ; le bruit de grenaille domine.
   3. Environ 13 V de sortie utile : :math:`R_f = 13/(4\times10^{-7})
      \approx 30` MΩ (en pratique 10 MΩ pour garder une marge).

Exercice 3.2 · NEP et puissance minimale
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Dans l'obscurité, un récepteur (:math:`R_f = 10` MΩ, amplificateur à
entrée JFET, :math:`I_d = 1` nA) est mesuré sur une bande de 1 kHz.

1. Calculer le bruit en courant et la NEP à 850 nm (:math:`\mathcal{R} =
   0.55` A/W).
2. Quelle puissance minimale peut-on détecter avec un SNR de 10 ?

.. solution::

   1. Johnson : :math:`\sqrt{4k_BT/R_f} = 0.040\ \text{pA}/\sqrt{\text{Hz}}` ;
      courant d'obscurité : :math:`\sqrt{2q \times 10^{-9}} = 0.018\
      \text{pA}/\sqrt{\text{Hz}}`. Total :math:`0.044\
      \text{pA}/\sqrt{\text{Hz}}`, NEP :math:`= 0.044/0.55 = 0.080\
      \text{pW}/\sqrt{\text{Hz}}`.
   2. :math:`P = 10 \times 0.080 \times \sqrt{1000} = 2.5` pW (on néglige
      le bruit de grenaille du signal, qui est ici très faible).

Exercice 3.3 · Lire une déviation d'Allan
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La déviation d'Allan d'un signal vaut :math:`10^{-2}` à :math:`\tau =
1` ms et décroît en :math:`\tau^{-1/2}`, jusqu'à un minimum, puis croît
en :math:`\tau^{+1}`. À :math:`\tau = 100` s, elle vaut
:math:`10^{-2}`.

1. Écrire :math:`\sigma_A(\tau)` comme la somme quadratique de deux
   termes et calculer :math:`\tau_{\text{opt}}`.
2. Quel est le bruit minimal atteignable ?

.. solution::

   1. :math:`\sigma_A^2 = a^2/\tau + b^2\tau^2` avec
      :math:`a = 10^{-2} \times \sqrt{10^{-3}} = 3.2\times10^{-4}\
      \text{s}^{1/2}` et :math:`b = 10^{-2}/100 = 10^{-4}\ \text{s}^{-1}`
      (chaque terme domine seul aux extrémités). La dérivée s'annule pour
      :math:`\tau^3 = a^2/(2b^2)`, soit :math:`\tau_{\text{opt}} =
      (10^{-7}/(2\times10^{-8}))^{1/3} = 1.7` s.
   2. :math:`\sigma_A = \sqrt{10^{-7}/1.7 + 10^{-8}\times 2.9} = 3.0\times10^{-4}`.
