TP5 · Mesure en 4 fils et auto-échauffement
===========================================

.. admonition:: Objectifs
   :class: objectives

   - Comprendre et pratiquer la mesure de résistance en 4 fils.
   - Mesurer l'erreur d'auto-échauffement d'une sonde de température
     résistive (Pt100) et en déduire la température vraie du milieu.

**Matériel** : sonde Pt100, multimètre DMM2000, alimentation, fils de
mesure de 1 m.

1 · Mesure de résistance en 4 fils
----------------------------------

Principe
~~~~~~~~

La méthode 4 fils s'affranchit de la résistance des fils de liaison. On
l'utilise quand celle-ci n'est pas négligeable devant la résistance à
mesurer. Si :math:`R_x` est la résistance à mesurer et :math:`R_f` celle
d'un fil (tous supposés identiques) :

- en 2 fils, on mesure :math:`R_x + 2R_f` ;
- en 4 fils, on mesure :math:`R_x`.

Expliquer pourquoi.

.. list-table::
   :class: borderless

   * - .. figure:: ../figures/tp_ohm_2fils.png
          :width: 100%

          Mesure en 2 fils.
     - .. figure:: ../figures/tp_ohm_4fils.png
          :width: 100%

          Mesure en 4 fils.

.. note::

   Les résistances additionnelles (environ 100 kΩ) placées entre les bornes
   de l'ohmmètre et les bornes « sense » n'interviennent pas : elles sont à
   la fois très supérieures à :math:`R_f` et très inférieures à la
   résistance d'entrée du voltmètre.

Manipulation
~~~~~~~~~~~~

1. Court-circuitez les entrées de l'appareil pour faire le zéro de
   l'ohmmètre.
2. Avec des fils de 1 m identiques, mesurez :math:`R_x + 2R_f` en 2 fils,
   puis :math:`R_x` en 4 fils. Indiquez :

   - la vraie valeur de :math:`R_x` ;
   - la valeur de :math:`R_f` déduite des mesures ;
   - les erreurs absolue et relative commises en utilisant la mesure 2 fils
     sans discernement, c'est-à-dire en croyant mesurer :math:`R_x` alors
     qu'on mesure :math:`R_x + 2R_f` ;
   - la valeur de :math:`R_x` mesurée directement aux bornes de l'appareil
     (sans fils de mesure).

Avec un appareil comme le DMM2000, on peut faire une mesure précise en 2
fils à condition d'inclure les fils de liaison lors du zéro de
l'ohmmètre. Indiquez la valeur de :math:`R_x` mesurée ainsi en 2 fils et
comparez-la aux précédentes.

- Quelle méthode préférer en ambiance propre (laboratoire) ou difficile
  (mesure industrielle) ?
- Sur le calibre 1 kΩ, quelle est la valeur maximale admissible de
  :math:`R_f` pour que l'erreur sur une résistance d'environ 100 Ω reste
  admissible, même en 2 fils non compensés ?

2 · Auto-échauffement d'un capteur résistif de température
----------------------------------------------------------

Théorie
~~~~~~~

Soit :math:`T_{Ci}` la température du capteur parcouru par le courant
:math:`I`, et :math:`T_C` la température (inconnue) qu'il aurait sans ce
courant : :math:`T_{Ci} - T_C` est l'erreur d'auto-échauffement.

On note :math:`G` les conductances thermiques et :math:`Z` les
résistances thermiques, avec les indices des milieux : C pour le capteur,
X pour le milieu étudié, A pour le milieu ambiant. :math:`T_{Ci}` résulte
de trois apports de puissance :

- :math:`G_{XC}\,(T_X - T_{Ci})`, venant du milieu étudié à la
  température :math:`T_X` ;
- :math:`G_{AC}\,(T_A - T_{Ci})`, venant du milieu ambiant à la
  température :math:`T_A` ;
- :math:`R_{Ci}\,I^2`, par effet Joule (:math:`R_{Ci}` : résistance du
  capteur à :math:`T_{Ci}`).

1. Montrer qu'à l'équilibre thermique

   .. math::

      T_{Ci} = \frac{G_{XC}\,T_X + G_{AC}\,T_A + R_{Ci}\,I^2}{G_{XC} + G_{AC}}.

2. On néglige désormais :math:`G_{AC}` devant :math:`G_{XC}`. Montrer que
   l'erreur d'auto-échauffement s'écrit

   .. math::

      T_{Ci} - T_X = Z_{XC}\,R_{Ci}\,I^2.

Il faut évaluer cette erreur pour corriger au besoin l'étalonnage dans les
conditions d'utilisation. Le constructeur ne fournit pas forcément
:math:`Z_{XC}` dans ces conditions : on fait donc deux mesures in situ,
avec deux courants :math:`I_1` et :math:`I_2`, à la même température du
milieu. Des couples :math:`(R_{C1}, T_{C1})` et :math:`(R_{C2}, T_{C2})`
on déduit, pour tout courant :math:`I` :

.. math::

   Z_{XC} = \frac{T_{C2} - T_{C1}}{R_{C2}\,I_2^2 - R_{C1}\,I_1^2},
   \qquad
   T_{Ci} - T_X = Z_{XC}\,R_{Ci}\,I^2.

Autre approche : si le coefficient de température :math:`h` de la
résistance thermométrique est constant entre :math:`T_{C1}` et
:math:`T_{C2}`,

.. math::

   R_{C1} = R_C\left[1 + h\,(T_{C1} - T_X)\right],
   \quad T_{C1} - T_X = Z_{XC}\,R_{C1}\,I_1^2,

.. math::

   R_{C2} = R_C\left[1 + h\,(T_{C2} - T_X)\right],
   \quad T_{C2} - T_X = Z_{XC}\,R_{C2}\,I_2^2.

On en déduit la valeur de :math:`R_C` à courant nul,

.. math::

   R_C = \frac{(n^2 - 1)\,R_{C1}\,R_{C2}}{n^2\,R_{C2} - R_{C1}},
   \qquad n = \frac{I_2}{I_1},

puis celle de :math:`T_C`, assimilée à :math:`T_X` puisque :math:`G_{AC}`
est négligée.

Manipulation
~~~~~~~~~~~~

Branchez la sonde Pt100 en série avec la résistance :math:`R_X`
caractérisée dans la première partie, et alimentez sous une tension
continue :math:`E = E_1 = 1` V.

.. figure:: ../figures/tp5_autoechauffement.png
   :width: 30%

   Sonde Pt100 en série avec :math:`R_X`.

En mesurant la tension :math:`V_{X1}` aux bornes de :math:`R_X`,
déterminez le courant :math:`I_1` ; en mesurant la tension :math:`V_{C1}`
aux bornes de la sonde, déterminez :math:`R_{Pt} = R_{C1}`. Recommencez
sous :math:`E = E_2 = 9` V pour obtenir :math:`I_2` et :math:`R_{C2}`.

De ces deux séries de mesures, déduisez :

- les températures :math:`T_{C1}` et :math:`T_{C2}` de la sonde sous les
  courants :math:`I_1` et :math:`I_2` ;
- la résistance thermique :math:`Z_{XC}` ;
- l'erreur d'auto-échauffement sous :math:`I_1` et sous :math:`I_2` ;
- la température exacte :math:`T_X` du milieu et la résistance
  :math:`R_C` correspondante.

Comparez cette valeur à celle mesurée directement par le DMM2000 en
ohmmètre, et estimez le courant délivré par le DMM2000 dans ce mode.

Table de la sonde Pt100
-----------------------

Résistance :math:`R_{Pt100}` (Ω) en fonction de la température
:math:`\theta` (°C) ; la ligne donne les dizaines, la colonne les unités.

.. list-table::
   :header-rows: 1
   :stub-columns: 1

   * - θ
     - +0
     - +1
     - +2
     - +3
     - +4
     - +5
     - +6
     - +7
     - +8
     - +9
   * - 0
     - 100,00
     - 100,39
     - 100,78
     - 101,17
     - 101,56
     - 101,95
     - 102,34
     - 102,73
     - 103,12
     - 103,51
   * - 10
     - 103,90
     - 104,29
     - 104,68
     - 105,07
     - 105,46
     - 105,85
     - 106,24
     - 106,63
     - 107,02
     - 107,40
   * - 20
     - 107,79
     - 108,18
     - 108,57
     - 108,96
     - 109,35
     - 109,73
     - 110,12
     - 110,51
     - 110,90
     - 111,29
   * - 30
     - 111,67
     - 112,06
     - 112,45
     - 112,83
     - 113,22
     - 113,61
     - 114,00
     - 114,38
     - 114,77
     - 115,15
   * - 40
     - 115,54
     - 115,93
     - 116,31
     - 116,70
     - 117,08
     - 117,47
     - 117,86
     - 118,24
     - 118,63
     - 119,01
   * - 50
     - 119,40
     - 119,78
     - 120,17
     - 120,55
     - 120,94
     - 121,32
     - 121,71
     - 122,09
     - 122,47
     - 122,86

Valeurs de la norme IEC 60751 (:math:`\alpha = 0{,}00385\ \text{K}^{-1}`).
