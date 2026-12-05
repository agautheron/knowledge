2 · Caméras CCD, CMOS et sCMOS
==============================

.. admonition:: Objectifs
   :class: objectives

   - Identifier les sources de bruit d'un capteur d'image et leur
     dépendance au temps de pose, à la température et au flux.
   - Mesurer et corriger les non-uniformités (DSNU, PRNU).
   - Connaître les particularités des capteurs sCMOS : bruit pixel par
     pixel, bruit télégraphique.
   - Lire une courbe de transfert photonique et un spectre spatial de bruit.

Inventaire des bruits d'un pixel
--------------------------------

En reprenant le modèle du :doc:`01_modele`, le bruit d'un pixel se
décompose en quatre familles.

.. list-table::
   :header-rows: 1
   :widths: 25 25 25 25

   * - Source
     - Variance (e⁻²)
     - Dépend de
     - Se réduit par
   * - Photons
     - :math:`\eta\mu_p`
     - flux, temps de pose
     - rien (limite physique)
   * - Courant d'obscurité
     - :math:`\mu_I\,t_{\text{exp}}`
     - température, temps de pose
     - refroidissement
   * - Lecture
     - :math:`\sigma_r^2`
     - électronique, vitesse de lecture
     - lecture lente, double échantillonnage
   * - Quantification
     - :math:`1/(12K^2)`
     - gain
     - gain plus élevé

Le **bruit d'obscurité** de la norme regroupe lecture et courant
d'obscurité :

.. math::

   \sigma_d^2 = \sigma_r^2 + \mu_I\,t_{\text{exp}} .

Ces quatre termes sont **temporels**. Viennent s'y ajouter deux bruits
**spatiaux**, présentés plus bas.

Le bruit de lecture
~~~~~~~~~~~~~~~~~~~

À la fin de la pose, la charge du pixel est convertie en tension par une
petite capacité, puis amplifiée. Le **bruit de remise à zéro**
(*reset noise*, ou bruit :math:`kTC`) de cette capacité vaut
:math:`\sqrt{k_BTC}/q` électrons, soit une trentaine d'électrons pour
10 fF à température ambiante. Il est éliminé par le **double
échantillonnage corrélé** (CDS) : on lit le niveau juste après la remise à
zéro, puis le niveau après transfert de la charge, et on soustrait. Il
reste le bruit thermique et en :math:`1/f` de l'amplificateur, qui
augmente avec la vitesse de lecture (la bande passante).

Ordres de grandeur : 5 à 15 e⁻ pour un CCD scientifique lu rapidement,
2 à 5 e⁻ lu lentement, 1 à 2 e⁻ pour un sCMOS, 10 à 30 e⁻ pour un CMOS
industriel bon marché.

Le courant d'obscurité
~~~~~~~~~~~~~~~~~~~~~~

Même sans lumière, l'agitation thermique crée des paires électron-trou
dans le silicium. Leur nombre croît linéairement avec le temps de pose,
avec une **variance égale à la moyenne** (statistique de Poisson) :

.. math::

   \mu_d(t_{\text{exp}}) = \mu_{d,0} + \mu_I\,t_{\text{exp}},
   \qquad
   \sigma_d^2(t_{\text{exp}}) = \sigma_{d,0}^2 + \mu_I\,t_{\text{exp}} .

Le courant d'obscurité croît exponentiellement avec la température. La
norme EMVA 1288 le modélise par un doublement tous les :math:`T_d` degrés :

.. math::

   \mu_I(T) = \mu_{I,\text{ref}}\;2^{(T - T_{\text{ref}})/T_d},

avec :math:`T_d` de l'ordre de 6 à 8 °C pour le silicium. Refroidir de
20 °C divise donc le courant d'obscurité par environ 8.

.. figure:: figures/bru_obscurite.png
   :width: 100%
   :align: center

   À gauche : signal d'obscurité en fonction du temps de pose, pour trois
   températures. L'ordonnée à l'origine est l'offset, la pente est le
   courant d'obscurité. À droite : courant d'obscurité en fonction de la
   température, en échelle logarithmique ; il double environ tous les
   6.5 °C.

On mesure :math:`\mu_I` de deux façons indépendantes : par la **pente du
signal** moyen et par la **pente de la variance** temporelle. Les deux
doivent concorder (après conversion par :math:`K`) ; un écart signale un
offset qui dérive, une mauvaise soustraction ou des pixels chauds.

Les non-uniformités
-------------------

Chaque pixel a son propre offset et son propre gain. La norme définit :

- la **DSNU** (*dark signal non-uniformity*) : écart-type spatial du
  signal d'obscurité moyen, en e⁻ ou en DN ;
- la **PRNU** (*photo response non-uniformity*) : écart-type spatial de la
  sensibilité, en pourcentage du signal moyen.

La DSNU vient surtout du courant d'obscurité, différent d'un pixel à
l'autre (elle croît donc avec le temps de pose), et des différences
d'offset entre colonnes sur un CMOS. La PRNU vient des variations de
surface photosensible, de microlentilles et de rendement quantique. Elle
vaut typiquement 0.5 à 2 %.

Mesure
~~~~~~

On moyenne :math:`L` images pour réduire le bruit temporel, puis on
calcule la variance spatiale :math:`\hat s_y^2` de l'image moyenne. Il
reste une part de bruit temporel, réduite d'un facteur :math:`L`, qu'il
faut retrancher :

.. math::

   \hat s_y^2 = s_y^2 + \frac{\sigma_y^2}{L} .

Avec :math:`L = 16` et un bruit spatial du même ordre que le bruit
temporel, l'erreur commise sans correction serait de 6 % sur la variance.
On retire également, avant ce calcul, les variations lentes dues à
l'éclairement (un éclairement non uniforme n'est pas une PRNU) :
la norme recommande de soustraire une tendance de bas degré ou de filtrer
passe-haut l'image moyenne.

Correction
~~~~~~~~~~

La **correction de plage uniforme** (*flat field correction*) applique à
chaque image

.. math::

   y_{\text{corr}} = \frac{y - \bar y_d}{\bar y_f - \bar y_d}\;
   \langle \bar y_f - \bar y_d\rangle,

où :math:`\bar y_d` est la moyenne d'images d'obscurité (même temps de
pose, même température) et :math:`\bar y_f` la moyenne d'images d'une
scène uniforme (*flat field*). Ces images de référence
apportent leur propre bruit temporel : il faut en moyenner suffisamment
pour qu'il reste négligeable devant celui des images corrigées.

Le bruit fixe structuré
~~~~~~~~~~~~~~~~~~~~~~~

Les non-uniformités ne sont pas toujours aléatoires : un capteur CMOS lit
ses pixels colonne par colonne, avec un amplificateur et un convertisseur
par colonne. Les différences entre ces circuits créent des **raies
verticales** ; les fluctuations d'alimentation pendant la lecture d'une
ligne créent des **raies horizontales**, qui changent d'une image à
l'autre. L'œil les détecte bien en dessous du bruit aléatoire, car elles
sont corrélées sur toute une ligne ou une colonne.

Pour les repérer, la norme utilise le **spectre spatial** du bruit : la
transformée de Fourier des lignes (ou des colonnes) de l'image,
moyennée.

.. figure:: figures/bru_spectre_spatial.png
   :width: 100%
   :align: center

   Spectre spatial d'une image d'obscurité, le long des lignes
   (:math:`\nu_x`) et des colonnes (:math:`\nu_y`), en cycles par pixel.
   Un bruit blanc donne un spectre plat, au niveau du bruit aléatoire. Le
   pic à :math:`\nu_x = 0.125` révèle un motif périodique de 8 colonnes
   (des convertisseurs partagés). Le niveau plus élevé le long de
   :math:`\nu_y` révèle un bruit de lignes : chaque ligne porte un
   décalage aléatoire, qui ajoute de la puissance dans cette seule
   direction.

CCD, CMOS et sCMOS
------------------

Dans un **CCD**, les charges sont transférées de pixel en pixel jusqu'à
un amplificateur unique : tous les pixels ont le même bruit de lecture et
le même gain. Le bruit est homogène et gaussien.

Dans un **CMOS** et un **sCMOS** (*scientific CMOS*), chaque pixel
possède son propre transistor d'amplification, et chaque colonne son
convertisseur. Le bruit de lecture est très faible en moyenne, mais
**il varie d'un pixel à l'autre**.

.. figure:: figures/bru_scmos.png
   :width: 90%
   :align: center

   Histogramme du bruit de lecture pixel par pixel pour un CCD et un sCMOS.
   Le CCD donne une distribution étroite. Le sCMOS a une médiane
   :math:`\tilde\sigma` plus faible, mais une longue queue de pixels
   bruyants, qui tire la moyenne quadratique
   :math:`\overline{\sigma}_{rms}` vers le haut.

La queue de distribution vient en partie du **bruit télégraphique**
(*random telegraph signal*, RTS) : un défaut du transistor piège et
libère un électron de façon aléatoire, et la sortie du pixel saute entre
deux ou trois niveaux. Ce bruit n'est pas gaussien : un pixel RTS peut
produire un « faux photon » isolé, ce qui gêne la microscopie de
localisation ou le comptage de photons.

Conséquences pratiques :

- les fabricants annoncent la **médiane** du bruit de lecture, plus
  flatteuse que la moyenne quadratique. La norme EMVA 1288 demande la
  moyenne quadratique ; comparez les deux ;
- une analyse fine (localisation de molécules uniques, imagerie à très
  bas flux) doit utiliser une **carte du bruit** pixel par pixel, mesurée
  sur quelques centaines d'images d'obscurité ;
- pour un sCMOS, :math:`K` peut aussi varier d'un pixel à l'autre : on peut
  tracer une courbe de transfert photonique par pixel, comme pour un
  spectromètre (voir le :doc:`05_spectrometres`).

La courbe de transfert photonique
---------------------------------

La relation :math:`\sigma_y^2 = \sigma_{y,d}^2 + K(\mu_y - \mu_{y,d})`
est l'outil principal de caractérisation. On la trace de deux manières.

.. figure:: figures/bru_ptc.png
   :width: 100%
   :align: center

   À gauche : variance temporelle en fonction du signal, corrigés de
   l'obscurité, pour une caméra simulée. La pente donne
   :math:`K = 0.420` DN/e⁻. À la saturation, la variance s'effondre :
   tous les pixels sont bloqués à la même valeur. À droite : bruit total
   (temporel et spatial) en fonction du signal, en échelles
   logarithmiques. On lit successivement trois pentes : 0 (bruit
   d'obscurité), 1/2 (bruit de photons) et 1 (PRNU).

**Représentation linéaire** (à gauche). C'est celle de la norme. On ajuste
une droite sur la partie linéaire, de 0 à environ 70 % de la saturation.
L'ordonnée à l'origine, si l'on n'a pas soustrait l'obscurité, donne
:math:`\sigma_{y,d}^2`. Une courbure vers le bas avant la saturation
indique une non-linéarité, une saturation partielle de certains pixels, ou
un écrêtage du convertisseur.

**Représentation logarithmique** (à droite). Popularisée par J. Janesick,
elle montre d'un coup d'œil quel bruit domine. Le bruit de photons
:math:`\sigma = \sqrt{K\mu}` (en DN) est une droite de pente 1/2 ; elle
coupe l'axe :math:`\sigma = 1` DN en :math:`\mu = 1/K`, ce qui donne une
lecture graphique du gain. Si l'on trace le bruit *total* (sans retirer le
bruit fixe), une pente 1 apparaît aux forts flux : c'est la PRNU, qui
croît proportionnellement au signal. Le point où les pentes 1/2 et 1 se
croisent, :math:`\mu_e = 1/\text{PRNU}^2`, indique le flux au-delà duquel
la correction de plage uniforme devient indispensable.

Exercices
---------

Exercice 2.1 · Lire une courbe de transfert
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Une caméra 16 bits donne les mesures suivantes (moyennes et variances
temporelles, en DN et DN²) :

.. list-table::
   :header-rows: 1

   * - :math:`\mu_y`
     - 100
     - 1100
     - 5100
     - 20100
     - 40100
   * - :math:`\sigma_y^2`
     - 36
     - 536
     - 2536
     - 10036
     - 20036

1. Calculer le gain :math:`K` en DN/e⁻ et son inverse en e⁻/DN.
2. Calculer le bruit d'obscurité en électrons.
3. La caméra sature à 60 000 DN (sans compter l'offset). Calculer la
   capacité de saturation et la dynamique.

.. solution::

   1. La variance augmente de 500 DN² quand le signal augmente de
      1000 DN : :math:`K = 0.5` DN/e⁻, soit 2 e⁻/DN.
   2. :math:`\sigma_{y,d}^2 = 36` DN², donc :math:`\sigma_{y,d} = 6` DN et
      :math:`\sigma_d = \sqrt{36 - 1/12}/0.5 = 12` e⁻.
   3. :math:`\mu_{e,\text{sat}} = 60\,000/0.5 = 120\,000` e⁻ ;
      :math:`\text{DR} = 120\,000/12 = 10\,000`, soit 80 dB.

Exercice 2.2 · Faut-il refroidir ?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Un capteur a un bruit de lecture de 3 e⁻ et un courant d'obscurité de
20 e⁻/s à 20 °C, qui double tous les 6.5 °C. On l'utilise avec des poses
de 10 s.

1. Calculer le bruit d'obscurité à 20 °C.
2. À quelle température faut-il refroidir pour que le courant
   d'obscurité contribue autant que le bruit de lecture ?
3. Quel est l'intérêt de refroidir davantage ?

.. solution::

   1. :math:`\sqrt{9 + 200} = 14.5` e⁻ : le courant d'obscurité domine
      largement.
   2. Il faut :math:`\mu_I t = 9`, soit :math:`\mu_I = 0.9` e⁻/s : il faut
      diviser par 22, soit :math:`\log_2 22 = 4.5` doublements, donc
      :math:`4.5 \times 6.5 = 29` °C de moins : environ −9 °C.
   3. À cette température, le bruit d'obscurité vaut
      :math:`\sqrt{18} = 4.2` e⁻. Refroidir indéfiniment ne le ferait
      descendre qu'à 3 e⁻, soit 30 % de mieux ; le gain n'est utile que si
      le signal est de l'ordre de quelques dizaines de photons.

Exercice 2.3 · DSNU et nombre d'images
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

On moyenne :math:`L = 8` images d'obscurité. La variance spatiale de
l'image moyenne vaut 4.0 DN², et la variance temporelle d'un pixel vaut
16 DN².

1. Calculer la DSNU.
2. Avec combien d'images l'erreur relative, sans correction, serait-elle
   inférieure à 5 % ?

.. solution::

   1. :math:`s^2 = 4.0 - 16/8 = 2.0` DN², DSNU = 1.4 DN. Sans la
      correction, on aurait trouvé 2.0 DN, soit 40 % de trop.
   2. Il faut :math:`16/L < 0.05 \times 2.0 \times 2`, en tolérant 10 %
      sur la variance (5 % sur l'écart-type) : :math:`L > 80` images.
      Retrancher le terme :math:`\sigma^2/L` est bien plus économique.
