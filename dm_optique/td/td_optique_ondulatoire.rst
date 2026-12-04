TD 2 · Optique ondulatoire
==========================

*Interférences et diffraction appliquées à l'imagerie biomédicale.*

Déroulement de la séance
------------------------

.. list-table::
   :header-rows: 1

   * - Durée
     - Documents
     - Calculatrice
     - Prérequis
   * - 3 h
     - Cours, formulaire ci-dessous
     - Autorisée
     - Interférences (Young, lames, Michelson, réseau), diffraction (fente,
       Rayleigh)

Les exercices sont classés par difficulté croissante (★ application directe
du cours, ★★ raisonnement en plusieurs étapes, ★★★ problème ouvert ou de
synthèse). Dans chaque exercice, les premières questions sont des
applications directes ; les questions marquées ★ en fin d'exercice sont des
approfondissements.

.. list-table::
   :header-rows: 1
   :widths: 8 32 40 8 12

   * - N°
     - Thème
     - Notions du cours
     - Niveau
     - Durée
   * - 1
     - Résolution du microscope et de l'œil
     - Critère de Rayleigh, ouverture numérique, immersion
     - ★
     - 25 min
   * - 2
     - Interférométrie du film lacrymal
     - Lame à faces parallèles, ordre d'interférence, cohérence
     - ★★
     - 25 min
   * - 3
     - Du Michelson à l'OCT
     - Michelson, contraste, longueur de cohérence
     - ★★
     - 30 min
   * - 4
     - Diffraction par une fibre musculaire
     - Réseau, diffraction par une fente, N fentes
     - ★★
     - 30 min
   * - 5
     - OCT spectral et spectromètre à réseau
     - Spectre cannelé, dispersion du réseau
     - ★★★
     - 30 min
   * - 6
     - Synthèse : hématies et holographie
     - Toutes les notions, lame à faces parallèles
     - ★★★
     - 30 min
   * - Bonus
     - Dermoscopie en lumière polarisée
     - Polariseur, angle de Brewster
     - ★
     - 10 min

Formulaire
----------

- Deux ondes : :math:`I = I_1 + I_2 + 2\sqrt{I_1 I_2}\cos\Delta\varphi`,
  avec :math:`\Delta\varphi = 2\pi\delta/\lambda` ; frange brillante
  :math:`\delta = p\lambda`, sombre :math:`\delta = (p + \tfrac12)\lambda` ;
  contraste :math:`V = (I_{\max} - I_{\min})/(I_{\max} + I_{\min})`.
- Longueur de cohérence : :math:`\ell_C = c\,\tau_C`. Pour une source de
  largeur spectrale :math:`\Delta\lambda` centrée sur :math:`\lambda_0`, on
  admettra :math:`\ell_C \approx \lambda_0^2/\Delta\lambda`. Deux ondes
  n'interfèrent que si :math:`|\delta| < \ell_C`.
- Lame à faces parallèles (air/lame/air), en réflexion :
  :math:`\delta = 2ne\cos r + \lambda/2`. Michelson :
  :math:`\delta = 2e\cos i`.
- Règle de réflexion : une réflexion sur un milieu plus réfringent
  introduit un déphasage :math:`\pi` (retard :math:`\lambda/2`) ; aucun sur
  un milieu moins réfringent.
- :math:`N` fentes de pas :math:`d` :
  :math:`I = a^2\sin^2(N\Delta\varphi/2)/\sin^2(\Delta\varphi/2)`,
  :math:`\Delta\varphi = 2\pi d\sin\theta/\lambda`. Réseau (incidence
  normale, :math:`\rho = 1/d`) : :math:`\sin\theta_p = p\rho\lambda` ;
  :math:`\mathrm{d}\theta/\mathrm{d}\lambda = p\rho/\cos\theta_p`.
- Fente de largeur :math:`a` :
  :math:`I = A^2\sin^2(\pi a\sin\theta/\lambda)/(\pi a\sin\theta/\lambda)^2` ;
  largeur de la frange centrale :math:`\Delta x = 2f\lambda/a`.
- Rayleigh : :math:`\theta_c = 1{,}22\,\lambda/D` ; microscope :
  :math:`\mathrm{NA} = n\sin\theta \approx nD/(2f_{\text{obj}})`,
  :math:`\Delta l = 0{,}61\,\lambda/\mathrm{NA}`.
- 1′ (minute d'arc) = :math:`2{,}91 \times 10^{-4}` rad ;
  :math:`c = 3{,}00 \times 10^8` m/s.

Exercice 1 ★ · Résolution du microscope et de l'œil (≈ 25 min)
--------------------------------------------------------------

.. admonition:: Données

   - Œil réduit : distance pupille-rétine :math:`f = 17` mm ; pupille
     :math:`D = 3` mm (vision diurne), 7 mm après dilatation.
   - Espacement des cônes : ≈ 2,5 µm au centre de la fovéa, ≈ 4 µm à 1°
     d'excentricité.
   - Fluorophore GFP : émission :math:`\lambda = 520` nm.
   - Objectif A : 60×, NA = 1,40 (immersion huile, :math:`n = 1{,}515`).
     Objectif B : 10×, NA = 0,25 (sec). Objectif C : 40×, NA = 1,30
     (huile).
   - Caméra : pixels de 6,5 µm.

.. rubric:: A. L'œil

**1.1** Rappeler le critère de Rayleigh. Calculer la limite de résolution
angulaire :math:`\theta_c` de l'œil pour :math:`\lambda = 555` nm, en
radians puis en minutes d'arc. Comparer à l'acuité visuelle « 10/10 »
(1′). (Le cours traite le cas :math:`D = 2` mm.)

**1.2** Calculer le rayon :math:`f\theta_c` de la tache de diffraction sur
la rétine et le comparer à l'espacement des cônes fovéaux. Commenter.

.. rubric:: B. Le microscope de fluorescence

**1.3** L'objet est plongé dans un milieu d'indice :math:`n` (air ou
huile), où la longueur d'onde vaut :math:`\lambda_n = \lambda/n`. La limite
angulaire s'écrit donc :math:`\theta_c = 1{,}22\,\lambda_n/D`. En utilisant
:math:`\mathrm{NA} = n\sin\theta \approx nD/(2f_{\text{obj}})`, retrouver
l'expression :math:`\Delta l = 0{,}61\,\lambda/\mathrm{NA}` (:math:`\lambda`
: longueur d'onde dans le vide). Que trouverait-on en oubliant de remplacer
:math:`\lambda` par :math:`\lambda_n` ?

**1.4** Calculer :math:`\Delta l` pour les objectifs A et B. Peut-on séparer
deux mitochondries distantes de 0,5 µm ? Deux vésicules synaptiques
distantes de 50 nm ?

**1.5** Expliquer, à l'aide de la longueur d'onde dans l'huile, l'intérêt de
l'immersion. Un objectif sec a au mieux NA ≈ 0,95 : quel est le gain en
résolution de l'objectif A ?

**1.6** Pour ne pas perdre de résolution, la taille d'un pixel ramenée dans
le plan objet doit être inférieure à :math:`\Delta l/2` (critère de
Nyquist). Vérifier ce critère pour les objectifs A et C. Proposer une
solution si nécessaire.

**1.7 ★** On veut imager la mosaïque des cônes à 1° d'excentricité avec un
ophtalmoscope à :math:`\lambda = 840` nm. Calculer la résolution sur la
rétine pour une pupille de 3 mm puis de 7 mm. Pourquoi, en pratique, la
dilatation seule ne suffit-elle pas ? (Indice : les défauts optiques de la
cornée et du cristallin.)

Rappel : les spectres cannelés
------------------------------

Les exercices 2 et 5 utilisent les spectres cannelés : relire le
:ref:`complément sur les spectres cannelés <dmo-spectres-canneles>` (origine, position
et espacement des cannelures, mesure d'une épaisseur, conditions
d'observation, ouverture vers l'OCT spectrale).

.. figure:: ../figures/dmo_spectre_cannele.png
   :width: 75%

   Spectre cannelé simulé pour :math:`\delta = 17{,}5\ \mu`\ m (film
   lacrymal de l'exercice 2), en fonction de :math:`\lambda` (a) et de
   :math:`\sigma = 1/\lambda` (b). Les points marquent les 11 maxima entre
   500 et 700 nm.

Exercice 2 ★★ · Interférométrie du film lacrymal (≈ 25 min)
-----------------------------------------------------------

Le film lacrymal qui recouvre la cornée comporte une fine couche lipidique
externe (quelques dizaines de nanomètres) et une couche aqueuse de quelques
micromètres. Son amincissement est un marqueur du syndrome de l'œil sec. On
l'étudie en éclairant la cornée sous incidence quasi normale
(:math:`i \approx r \approx 0`) avec une source de lumière blanche (lampe
halogène, spectre continu de 400 à 800 nm), puis en analysant la lumière
réfléchie avec un spectromètre de résolution 2 nm.

.. admonition:: Données

   - Indices : air 1,000 ; lipides :math:`n_L = 1{,}48` ; couche aqueuse
     :math:`n_A = 1{,}337` ; épithélium cornéen :math:`n_C = 1{,}376`.
   - On ne considère que les deux premiers rayons réfléchis
     (:math:`R_1` et :math:`R_2` dans le schéma du cours).

**2.1** À l'aide de la règle de réflexion du formulaire, justifier le terme
:math:`\lambda/2` dans la formule du cours
:math:`\delta = 2ne\cos r + \lambda/2` pour une lame de verre dans l'air.

.. rubric:: A. Couche aqueuse (on néglige la couche lipidique)

**2.2** La couche aqueuse est comprise entre l'air et la cornée. Préciser
les déphasages à la réflexion sur chaque interface. En déduire la différence
de marche :math:`\delta` et la condition sur :math:`\lambda` pour une frange
brillante.

**2.3** Le spectre réfléchi est cannelé. On compte 11 maxima entre
:math:`\lambda_a = 500{,}0` nm et :math:`\lambda_b = 700{,}0` nm, le
premier et le dernier coïncidant avec ces bornes. Déterminer les ordres
d'interférence :math:`p_a` et :math:`p_b`, puis l'épaisseur :math:`e_A`.

**2.4** Estimer l'écart entre deux maxima voisins vers 600 nm. La
résolution du spectromètre (2 nm) suffit-elle ?

**2.5** Un clinicien regarde la même cornée, éclairée par la même lampe, à
l'œil nu (sensible de 400 à 700 nm). Voit-il des franges dues à la couche
aqueuse ? Répondre en comparant :math:`\delta` à la longueur de cohérence de
la lumière blanche, puis à celle de la lumière reçue par un pixel du
spectromètre (bande de 2 nm). Pourquoi faut-il une source à large spectre
pour cette mesure ?

.. rubric:: B. Couche lipidique

**2.6** Pour la couche lipidique (air/lipides/aqueux), préciser les
déphasages à la réflexion. Montrer qu'une couche très mince
(:math:`e \ll \lambda`) apparaît sombre en réflexion (comparer à la frange
noire de la lame de savon du cours).

**2.7 ★** Calculer l'épaisseur minimale :math:`e_L` donnant une réflexion
maximale à :math:`\lambda = 550` nm. Expliquer pourquoi les couleurs
interférentielles de la couche lipidique permettent de grader cliniquement
sa qualité, alors que la couche aqueuse n'en présente pas.

Exercice 3 ★★ · Du Michelson à la tomographie par cohérence optique (≈ 30 min)
------------------------------------------------------------------------------

La tomographie par cohérence optique (OCT) produit des coupes du tissu, en
particulier de la rétine, avec une résolution de quelques micromètres. Elle
repose sur un interféromètre de Michelson : un bras contient un miroir de
référence mobile, l'autre bras le tissu, dont les différentes couches
renvoient une faible partie de la lumière. On travaille en incidence normale
(:math:`i = 0`).

.. figure:: ../figures/dmo_michelson.png
   :width: 50%

   Principe de l'OCT : la source S éclaire un Michelson dont la séparatrice
   :math:`L_s` envoie la lumière vers le miroir de référence :math:`M_1`
   (mobile, vitesse :math:`v`) et vers le tissu (couches à la profondeur
   :math:`z`) ; le détecteur D enregistre les interférences.

.. admonition:: Données

   - Diode superluminescente (SLD) : :math:`\lambda_0 = 840` nm, largeur
     spectrale :math:`\Delta\lambda = 50` nm.
   - Indice moyen de la rétine : :math:`n = 1{,}38`. Vitesse du miroir de
     référence : :math:`v = 20` mm/s.

.. rubric:: A. Échauffement : Michelson éclairé par un laser

**3.1** Le Michelson est éclairé par un laser He-Ne
(:math:`\lambda = 632{,}8` nm) ; les deux bras renvoient la même intensité
:math:`I_0`. Exprimer :math:`I` en fonction de l'épaisseur :math:`e` de la
lame d'air équivalente. Quel est le contraste :math:`V` ?

**3.2** En déplaçant le miroir, on voit disparaître 50 anneaux au centre de
la figure. De combien et dans quel sens le miroir a-t-il bougé ?

**3.3** On remplace un miroir par un tissu qui ne renvoie que
:math:`I_2 = 10^{-4} I_1`. Calculer le contraste :math:`V`. Montrer que le
terme d'interférence est proportionnel à :math:`\sqrt{I_2}` et non à
:math:`I_2` : pourquoi est-ce un avantage pour détecter des signaux
faibles ?

.. rubric:: B. Source de faible cohérence

**3.4** Calculer la longueur de cohérence :math:`\ell_C` et le temps de
cohérence :math:`\tau_C` de la SLD. Comparer à un laser He-Ne
(:math:`\Delta\lambda \approx 0{,}002` nm).

**3.5** Avec la SLD, on n'observe des franges que lorsque
:math:`|\delta| < \ell_C`. Expliquer, à l'aide de la notion de trains
d'onde, pourquoi cela permet de localiser un réflecteur en profondeur,
contrairement au laser.

**3.6** On admet que deux couches sont séparées si leurs signaux sont
distants d'au moins :math:`\ell_C` en différence de marche. En déduire la
résolution axiale :math:`\Delta z` dans l'air, puis dans la rétine.

**3.7** Le miroir se déplaçant à la vitesse :math:`v`, montrer que
l'intensité détectée est modulée à une fréquence :math:`f_D` que l'on
calculera.

**3.8 ★** Lors d'un balayage, les deux salves de franges les plus intenses
(membrane limitante interne et épithélium pigmentaire) sont obtenues pour
deux positions du miroir distantes de 0,338 mm. En déduire l'épaisseur de la
rétine. Pour la peau, on utilise souvent :math:`\lambda_0 = 1310` nm,
:math:`\Delta\lambda = 100` nm : calculer :math:`\Delta z` et proposer une
raison à ce choix.

Exercice 4 ★★ · Diffraction laser par une fibre musculaire (≈ 30 min)
---------------------------------------------------------------------

La striation d'une fibre de muscle squelettique est périodique ; le pas est
la longueur de sarcomère :math:`s`, succession d'une bande A (myosine,
dense) et d'une bande I (plus claire). Éclairée par un laser, une fibre
isolée se comporte comme un réseau de pas :math:`d = s` : c'est une méthode
classique de mesure de :math:`s` en physiologie. Le faisceau traverse la
fibre et donne sur un écran une série de taches (ordres 0, ±1, ±2, …).

Lors de la contraction (théorie des filaments glissants), les filaments fins
d'actine glissent entre les filaments épais de myosine sans que ces
filaments changent de longueur. La bande A, dont la longueur est celle des
filaments de myosine, reste donc constante ; la bande I, qui ne contient que
de l'actine, raccourcit lors d'une contraction et s'allonge lors d'un
étirement. La longueur de sarcomère :math:`s = A + I` diminue ainsi à la
contraction (d'environ 2,4 µm au repos jusqu'à 2,0 µm ou moins).

.. admonition:: Données

   - Laser He-Ne : :math:`\lambda = 632{,}8` nm ; diamètre du faisceau sur
     la fibre : 1,0 mm.
   - Écran à :math:`D = 10{,}0` cm de la fibre, perpendiculaire au faisceau
     incident.
   - Modèle : réseau de :math:`N` fentes transparentes de largeur :math:`a`
     (bande I), de pas :math:`s`.

**4.1** La distance entre les taches d'ordre +1 et −1 vaut 5,47 cm. À l'aide
de l'équation fondamentale du réseau, calculer :math:`s`. (Attention : on ne
peut pas confondre :math:`\sin\theta` et :math:`\theta`.)

**4.2** Où se trouvent les taches d'ordre ±2 ? Combien d'ordres peut-on
observer au maximum ?

**4.3** On étire le muscle jusqu'à :math:`s = 2{,}80` µm. Calculer la
nouvelle position :math:`x_1` de l'ordre 1. Dans quel sens se déplacent les
taches lors d'une contraction ? Intérêt de la méthode ?

**4.4** Par analogie avec la figure diffracto-interférentielle des fentes
d'Young du cours, écrire l'intensité diffractée par les :math:`N` fentes.
Identifier le facteur de diffraction et le facteur d'interférence.

**4.5** On constate que l'ordre 3 est pratiquement éteint. Interpréter.
Sachant que la bande I est plus étroite que la bande A, déterminer
:math:`a` puis la longueur de la bande A. Comparer à la longueur des
filaments de myosine (≈ 1,6 µm).

**4.6 ★** D'après la formule des :math:`N` fentes, le premier zéro autour
d'un maximum principal correspond à une variation
:math:`\Delta(\sin\theta) = \lambda/(Ns)`. Calculer la demi-largeur
angulaire de l'ordre 1 pour un réseau parfait éclairé sur 1,0 mm. On mesure
en fait une demi-largeur de 1,5 mm sur l'écran : montrer que cela traduit
une dispersion des longueurs de sarcomère et estimer :math:`\delta s/s`.

**4.7 ★** Le muscle se contracte jusqu'à :math:`s = 2{,}00` µm. En
utilisant la longueur de bande A trouvée en 4.5, calculer la nouvelle
largeur :math:`a` de la bande I et le rapport :math:`a/s`. Où se trouve
l'ordre 1 ? L'ordre 3 est-il toujours éteint ? Qu'apporte donc la mesure des
intensités des ordres, en plus de leurs positions ?

Exercice 5 ★★★ · OCT spectral et spectromètre à réseau (≈ 30 min)
-----------------------------------------------------------------

Dans l'OCT « spectral », le miroir de référence est fixe et le détecteur est
remplacé par un spectromètre à réseau : on enregistre l'intensité en
fonction de :math:`\lambda`. On considère un réflecteur unique, de
réflectivité :math:`R \ll 1`, situé à une distance :math:`z` (dans l'air)
au-delà de la position où les deux bras sont égaux.

.. admonition:: Données

   - Même source qu'à l'exercice 3 : :math:`\lambda_0 = 840` nm,
     :math:`\Delta\lambda = 50` nm.
   - Spectromètre : barrette de 2048 pixels de 10 µm couvrant
     :math:`\Delta\lambda_{\text{tot}} = 100` nm centrés sur
     :math:`\lambda_0` ; réseau en transmission éclairé sous incidence
     normale, utilisé dans l'ordre :math:`p = 1`, suivi d'une lentille de
     focale :math:`f`.

.. rubric:: A. Le spectre cannelé

**5.1** Exprimer la différence de marche :math:`\delta` entre les deux
ondes. Montrer que, pour chaque longueur d'onde, l'intensité détectée est
:math:`I(\lambda) = S(\lambda)\,[1 + R + 2\sqrt{R}\cos(4\pi z/\lambda)]`, où
:math:`S(\lambda)` est le spectre de la source. Que vaut l'ordre
d'interférence ? Faire le lien avec l'exercice 2.

**5.2** Montrer que l'écart entre deux maxima voisins du spectre vaut
:math:`\Delta\lambda_c \approx \lambda_0^2/(2z)`. Calculer
:math:`\Delta\lambda_c` et le nombre de cannelures sur la barrette pour
:math:`z = 1` mm. Expliquer qualitativement comment on retrouve la
profondeur :math:`z` à partir du spectre, et ce que l'on obtient avec
plusieurs réflecteurs.

**5.3** Chaque pixel reçoit une bande
:math:`\delta\lambda = \Delta\lambda_{\text{tot}}/2048`. Pour être
correctement mesurée, une cannelure doit couvrir au moins 2 pixels. En
déduire la profondeur maximale imageable :math:`z_{\max}`, dans l'air puis
dans la rétine.

.. rubric:: B. Le spectromètre

**5.4** Montrer qu'un réseau de 1200 traits/mm ne convient pas à 840 nm dans
l'ordre 1. Avec :math:`\rho = 600` traits/mm, calculer :math:`\theta_1` pour
:math:`\lambda_0` et la dispersion :math:`\mathrm{d}\theta/\mathrm{d}\lambda`
(en rad/nm).

**5.5** Déterminer la focale :math:`f` permettant d'étaler exactement
:math:`\Delta\lambda_{\text{tot}}` sur la longueur de la barrette.

**5.6 ★** Deux longueurs d'onde :math:`\lambda` et
:math:`\lambda + \delta\lambda` sont séparées si le maximum d'ordre
:math:`p` de l'une tombe sur le premier zéro de l'autre (critère de Rayleigh
appliqué au réseau). En utilisant le résultat admis en 4.6, montrer que
:math:`\delta\lambda = \lambda/(pN)`, où :math:`N` est le nombre de traits
éclairés. Quel diamètre minimal de faisceau faut-il sur le réseau pour
résoudre :math:`\delta\lambda` ? Que se passe-t-il pour les réflecteurs
profonds si ce n'est pas le cas ?

Exercice 6 ★★★ · Synthèse : hématies, diffraction et holographie (≈ 30 min)
---------------------------------------------------------------------------

On caractérise des globules rouges (hématies), disques biconcaves d'environ
7,5 µm de diamètre, d'abord par diffraction (mesure sur une population),
puis par microscopie holographique numérique (DHM, mesure cellule par
cellule).

.. rubric:: A. Diffraction par une suspension d'hématies

Une suspension diluée est éclairée par un laser He-Ne collimaté
(:math:`\lambda = 632{,}8` nm) ; on observe la figure de diffraction dans le
plan focal d'une lentille de focale :math:`f = 50` mm. On assimile chaque
hématie à un disque opaque de diamètre :math:`d`.

.. admonition:: Théorème de Babinet (admis)

   Deux écrans sont complémentaires si les parties transparentes de l'un
   sont exactement les parties opaques de l'autre (par exemple un trou
   circulaire et un disque opaque de même diamètre). D'après le principe de
   Huygens-Fresnel, les champs diffractés s'ajoutent :
   :math:`E_{\text{trou}} + E_{\text{disque}} = E_{\text{sans écran}}`. Or,
   sans écran, le faisceau parallèle est focalisé en un seul point, le
   centre du plan focal. Hors du centre, on a donc
   :math:`E_{\text{disque}} = -E_{\text{trou}}`, et les deux écrans donnent
   la même intensité.

**6.1** a) Déduire du théorème de Babinet l'allure de la figure de
diffraction d'une hématie : où se trouvent les anneaux sombres ? Que voit-on
au centre de la figure, et quelle précaution expérimentale cela
impose-t-il ? b) Les hématies sont réparties au hasard. Pourquoi la figure
observée est-elle celle d'une seule hématie, multipliée par leur nombre ?
(Penser aux déphasages entre les ondes issues de deux cellules
différentes.)

**6.2** Le premier anneau sombre a un rayon de 5,2 mm. En déduire le
diamètre :math:`d` des hématies.

**6.3** Dans la sphérocytose héréditaire, les hématies deviennent sphériques
de diamètre ≈ 6,2 µm. Prévoir le rayon du premier anneau sombre. Quelle est
la principale limite du modèle « disque opaque » ?

.. rubric:: B. Microscopie holographique numérique

L'onde transmise par l'hématie, agrandie par un objectif (:math:`M = 40`,
NA = 0,75), arrive sur la caméra en incidence normale. Elle interfère avec
une onde de référence plane inclinée d'un angle :math:`\alpha` (montage
« hors axe »). On enregistre l'intensité, dont on extrait la phase
:math:`\varphi(x)` de l'onde objet.

.. admonition:: Données

   - Pixels de la caméra : :math:`p_x = 3{,}45` µm.
   - Indice de l'hématie :math:`n_c = 1{,}400` ; milieu
     :math:`n_m = 1{,}335` ; épaisseur 2,5 µm au bourrelet, 1,0 µm au
     centre.
   - Bruit de phase : :math:`\sigma_\varphi = 0{,}02` rad.
   - Lamelle couvre-objet : épaisseur 170 µm, indice 1,52.

**6.4** Sans objet, montrer que la différence de marche entre les deux ondes
au point :math:`x` de la caméra est :math:`\delta = x\sin\alpha` (analogie
avec le réseau). En déduire l'intensité et l'interfrange :math:`\Lambda`.
Avec l'hématie, l'onde objet est retardée d'une phase :math:`\varphi(x)` :
montrer que les franges sont décalées de :math:`\varphi\Lambda/(2\pi)`.

**6.5** Deux contraintes fixent :math:`\alpha` : (i) chaque interfrange doit
couvrir au moins 2 pixels ; (ii) il faut au moins 2 franges dans le plus
petit détail résolu, dont la taille sur la caméra est :math:`M\Delta l`. En
déduire l'intervalle d'angles :math:`\alpha` admissibles.

**6.6** Exprimer la différence de chemin optique puis le déphasage
:math:`\varphi` introduits par une épaisseur :math:`h` d'hématie. Calculer
:math:`\varphi` au bourrelet et au centre, et le décalage de franges
correspondant. Pour quelle épaisseur :math:`\varphi` atteindrait-il
:math:`2\pi` (ambiguïté de mesure) ?

**6.7** Calculer la plus petite variation d'épaisseur :math:`\delta h`
mesurable compte tenu de :math:`\sigma_\varphi`. Comparer à la résolution
latérale :math:`\Delta l`. Commenter.

**6.8 ★** Avec un laser He-Ne (:math:`\ell_C` de plusieurs dizaines de cm),
les réflexions sur les deux faces de la lamelle produisent des franges
parasites. En traitant la lamelle comme une lame à faces parallèles,
calculer la différence de marche correspondante, puis la largeur spectrale
minimale :math:`\Delta\lambda` de la source pour faire disparaître ces
franges. Quelle nouvelle contrainte cela impose-t-il sur les longueurs des
deux bras de l'interféromètre ?

Exercice bonus ★ · Dermoscopie en lumière polarisée (≈ 10 min)
--------------------------------------------------------------

En dermatologie, un dermoscope éclaire la peau et en forme une image
agrandie. La réflexion spéculaire à la surface (couche cornée) éblouit et
masque les structures sous-cutanées (pigments, vaisseaux). On utilise pour
l'éliminer un polariseur :math:`P_1` à l'éclairage et un analyseur
:math:`P_2` devant la caméra.

**B.1** La source émet une lumière naturelle d'intensité :math:`I_0`.
Quelle intensité est transmise par :math:`P_1` ? Justifier.

**B.2** La lumière polarisée rectilignement (amplitude :math:`E`) arrive sur
:math:`P_2` dont l'axe fait un angle :math:`\theta` avec celui de
:math:`P_1`. En décomposant le champ selon l'axe de :math:`P_2` et sa
perpendiculaire (comme dans le cours), montrer que l'intensité transmise est
:math:`(I_0/2)\cos^2\theta` (loi de Malus). Que se passe-t-il pour des
polariseurs croisés ?

**B.3** La réflexion spéculaire conserve la polarisation, alors que la
lumière qui a pénétré dans le derme est diffusée de nombreuses fois et
ressort non polarisée. Avec :math:`P_1` et :math:`P_2` croisés, que devient
chacune des deux contributions ? Quel est l'intérêt clinique ?

**B.4** Autre méthode : calculer l'angle de Brewster pour la couche cornée
(:math:`n = 1{,}55`) et pour le film lacrymal (:math:`n = 1{,}337`). Sous
cette incidence, quelle polarisation de l'éclairage faut-il choisir pour
supprimer le reflet de surface ?
