5 · Spectromètres
=================

.. admonition:: Objectifs
   :class: objectives

   - Appliquer le modèle linéaire à un spectromètre à barrette.
   - Calculer une réflectance ou une transmittance corrigée de l'obscurité
     et propager son incertitude, longueur d'onde par longueur d'onde.
   - Choisir entre temps d'intégration, moyennage et regroupement de
     pixels.
   - Reconnaître les erreurs systématiques : obscurité qui dérive, lumière
     parasite, non-linéarité.

Un spectromètre est une caméra
------------------------------

Un spectromètre compact disperse la lumière avec un réseau sur une
**barrette** de pixels (CCD ou CMOS), chacun correspondant à une bande de
longueurs d'onde. Tout ce qui a été dit des caméras s'applique donc, pixel
par pixel : modèle linéaire, bruit de photons, bruit de lecture, courant
d'obscurité, non-uniformités. Deux différences importantes :

- le signal varie énormément d'un pixel à l'autre, car il est le produit
  du spectre de la source, de l'efficacité du réseau et du rendement
  quantique du détecteur : **le rapport signal sur bruit dépend fortement
  de la longueur d'onde** ;
- la mesure utile est presque toujours un **rapport** à une référence
  (réflectance, transmittance, absorbance), ce qui fait intervenir trois
  spectres, chacun bruité.

Correction d'obscurité et de référence
--------------------------------------

On acquiert, au même temps d'intégration :

- un spectre d'obscurité :math:`S_d` (obturateur fermé ou source éteinte) ;
- un spectre de référence :math:`S_{\text{ref}}` (étalon blanc diffusant
  de réflectance connue :math:`R_{\text{ref}}`, ou trajet sans
  échantillon pour une transmittance) ;
- le spectre de l'échantillon :math:`S`.

La réflectance vaut alors

.. math::

   R(\lambda) = \frac{S(\lambda) - S_d(\lambda)}
   {S_{\text{ref}}(\lambda) - S_d(\lambda)}\;R_{\text{ref}}(\lambda) .

Cette formule corrige à la fois l'offset et le courant d'obscurité (par
:math:`S_d`), et la réponse spectrale de l'ensemble source, optique,
réseau et détecteur (par :math:`S_{\text{ref}}`), y compris la PRNU des
pixels.

.. figure:: figures/bru_spectro.png
   :width: 100%
   :align: center

   À gauche : spectres bruts de la référence, de l'échantillon et de
   l'obscurité, en DN. À droite : rapport signal sur bruit de la
   réflectance calculée, pour une acquisition unique (:math:`N = 1`) et
   pour la moyenne de 16 acquisitions. Le SNR suit la forme du spectre de
   la lampe et s'effondre aux extrémités, où le signal approche du niveau
   d'obscurité.

Propagation de l'incertitude
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Notons :math:`s = S - S_d` et :math:`r = S_{\text{ref}} - S_d` les signaux
nets, en électrons. Si les trois spectres sont indépendants, les
dérivées partielles de :math:`R` donnent

.. math::

   \frac{\sigma_R^2}{R^2} =
   \frac{\sigma_S^2}{s^2} + \frac{\sigma_{\text{ref}}^2}{r^2}
   + \sigma_{d}^2\left(\frac1s - \frac1r\right)^2 .

Le dernier terme montre que le bruit de :math:`S_d` agit sur le numérateur
et sur le dénominateur ; il disparaît quand :math:`s = r`. Dans le régime
limité par le bruit de photons (:math:`\sigma_S^2 = s`,
:math:`\sigma_{\text{ref}}^2 = r`) :

.. math::

   \text{SNR}(R) \approx \left(\frac1s + \frac1r\right)^{-1/2} .

Ce SNR est **limité par le plus faible des deux signaux**. Il est inutile
de mesurer la référence avec beaucoup plus de précision que l'échantillon,
mais une référence trop bruitée dégrade toutes les mesures qui
l'utilisent : on la moyenne au moins autant que l'échantillon.

Le script ``spectro_snr`` (fiche
:doc:`/modes_operatoires/bruit_spectrometre`) effectue ce calcul pixel par pixel à partir de
:math:`N` répétitions de chaque spectre, en utilisant les écarts-types
**mesurés** plutôt que le modèle : on obtient une barre d'erreur honnête
même si le modèle de bruit est imparfait.

Le gain d'un spectromètre sans source étalonnée
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Comme le signal varie d'un pixel à l'autre, **un seul spectre de
référence contient déjà toute une courbe de transfert photonique** : en
traçant, pour chaque pixel, la variance temporelle en fonction du signal
moyen (corrigés de l'obscurité), on obtient une droite de pente :math:`K`.
On en déduit le nombre de photoélectrons par pixel, et donc la limite de
bruit de photons de chaque mesure.

Stratégies d'acquisition
------------------------

Choisir le temps d'intégration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Le temps d'intégration se règle sur le spectre de **référence**, le plus
intense : son maximum doit atteindre 70 à 85 % de la saturation. Au-delà,
on risque la non-linéarité ou la saturation d'un pixel ; en deçà, on
perd du SNR. Les spectres d'obscurité et de l'échantillon sont ensuite
acquis **au même temps d'intégration**.

Moyenner ou allonger ?
~~~~~~~~~~~~~~~~~~~~~~

Pour un temps total :math:`T` donné, on peut faire une acquisition de
durée :math:`T` ou moyenner :math:`N` acquisitions de durée :math:`T/N` :

- si le **bruit de photons** domine, les deux sont équivalents ;
- si le **bruit de lecture** domine, une acquisition longue est meilleure :
  :math:`N` lectures ajoutent :math:`N\sigma_r^2` au lieu de
  :math:`\sigma_r^2` ;
- mais la saturation limite le temps d'intégration : au-delà, seul le
  moyennage permet d'augmenter le SNR, qui croît alors comme
  :math:`\sqrt N`.

Regrouper des pixels
~~~~~~~~~~~~~~~~~~~~

La résolution spectrale d'un spectromètre compact couvre souvent
plusieurs pixels. Moyenner :math:`b` pixels voisins (regroupement ou
lissage) multiplie le SNR par :math:`\sqrt b` sans perte de résolution
réelle, tant que :math:`b` reste inférieur à la largeur de la fonction
d'appareil. Attention : le bruit des pixels lissés devient **corrélé**,
et un ajustement ultérieur doit en tenir compte.

Les erreurs systématiques
-------------------------

Le bruit aléatoire n'est souvent pas la principale source d'erreur d'une
mesure spectrale.

**Dérive de l'obscurité.** Le spectre d'obscurité dépend de la
température du détecteur, qui varie pendant les premières dizaines de
minutes après la mise sous tension. On laisse le spectromètre se
stabiliser, et on remesure l'obscurité régulièrement. Certains
spectromètres disposent de pixels masqués (« obscurité électrique ») qui
permettent de suivre l'offset à chaque acquisition.

**Dérive de la source.** Une lampe halogène dérive de quelques pourcents
dans la première heure. On remesure la référence à une période inférieure
au temps optimal donné par la déviation d'Allan (:doc:`03_photodiodes`),
ou l'on utilise un montage à double voie.

**Lumière parasite.** Une petite fraction de la lumière est diffusée par
le réseau et les parois et atteint des pixels qui ne lui correspondent
pas. Elle est négligeable sur une réflectance de 50 %, mais domine la
mesure d'une absorbance élevée ou d'une raie faible à côté d'une raie
intense. On la mesure en plaçant devant l'entrée un filtre passe-haut
coupant : le signal qui subsiste du côté coupé est de la lumière
parasite.

**Ordres supérieurs.** Le réseau envoie aussi le second ordre de
:math:`\lambda/2` à la position de :math:`\lambda` : un filtre d'ordre est
nécessaire si le spectre s'étend sur plus d'une octave.

**Non-linéarité.** Beaucoup de spectromètres à barrette CCD s'écartent de
la linéarité de quelques pourcents près de la saturation. Le fabricant
fournit souvent un polynôme de correction ; on le vérifie en traçant le
signal en fonction du temps d'intégration à éclairement constant.

Exercices
---------

Exercice 5.1 · SNR d'une réflectance
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Un spectromètre a un gain :math:`K = 0.15` DN/e⁻ et un bruit d'obscurité
de 12 e⁻. À 500 nm, la référence donne 6000 DN nets et l'échantillon
1500 DN nets.

1. Calculer les signaux en électrons et la réflectance.
2. Calculer le SNR de la réflectance pour une acquisition unique.
3. Combien d'acquisitions faut-il moyenner pour obtenir :math:`R` à
   0.1 % près (en valeur relative) ?

.. solution::

   1. :math:`r = 40\,000` e⁻, :math:`s = 10\,000` e⁻, :math:`R = 0.25`.
   2. :math:`\sigma_S^2 = 10\,144`, :math:`\sigma_{\text{ref}}^2 =
      40\,144`, et le terme d'obscurité :math:`144 \times (10^{-4} -
      2.5\times10^{-5})^2 \approx 8\times10^{-7}`, négligeable. On obtient
      :math:`\sigma_R^2/R^2 = 1.01\times10^{-4} + 2.5\times10^{-5} =
      1.26\times10^{-4}`, soit SNR = 89.
   3. Il faut un SNR de 1000 : :math:`N = (1000/89)^2 \approx 127` acquisitions
      (de l'échantillon et de la référence).

Exercice 5.2 · Moyenner ou allonger ?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Dans le domaine proche infrarouge, le même spectromètre ne reçoit que
50 e⁻ par pixel en 100 ms, avec un bruit de lecture de 12 e⁻ (courant
d'obscurité négligeable).

1. Calculer le SNR d'une acquisition de 100 ms, puis de la moyenne de 10
   acquisitions de 100 ms.
2. Calculer le SNR d'une acquisition unique de 1 s. Conclure.

.. solution::

   1. :math:`50/\sqrt{50 + 144} = 3.6` ; moyenne de 10 :
      :math:`3.6\sqrt{10} = 11.4`.
   2. :math:`500/\sqrt{500 + 144} = 19.7`. À bas flux, dominé par le bruit
      de lecture, il vaut mieux allonger le temps d'intégration, à
      condition que les pixels les plus éclairés ne saturent pas.

Exercice 5.3 · Lumière parasite
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Un spectromètre a un taux de lumière parasite de :math:`10^{-3}` (fraction
du signal moyen de référence ajoutée uniformément à tous les pixels). On
mesure une solution d'absorbance 3 (transmittance :math:`10^{-3}`).

1. Quelle transmittance mesure-t-on ? Quelle absorbance ?
2. Quel taux de lumière parasite faudrait-il pour mesurer cette absorbance
   à 0.01 près ?

.. solution::

   1. Le signal transmis vaut :math:`10^{-3} + 10^{-3}` (relativement à la
      référence), la référence :math:`1 + 10^{-3}` : :math:`T \approx
      2\times10^{-3}` et :math:`A = 2.7`. L'erreur est de 0.3 unité
      d'absorbance, bien plus grande que le bruit.
   2. :math:`A_{\text{mes}} = -\log_{10}(10^{-3} + p) = 3 - 0.01` donne
      :math:`10^{-3}+p = 10^{-2.99} = 1.023\times10^{-3}`, soit
      :math:`p = 2.3\times10^{-5}`. Il faut un spectromètre double ou
      un filtrage spectral très soigné.
