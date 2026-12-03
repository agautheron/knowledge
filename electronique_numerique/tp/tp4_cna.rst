TP4 · Convertisseur numérique-analogique
========================================

.. admonition:: Objectifs
   :class: objectives

   - Étudier un convertisseur numérique-analogique (CNA) à échelle R-2R.
   - Câbler un amplificateur opérationnel (TL081).
   - Mesurer la caractéristique du CNA et discuter sa linéarité.

1 · Étude théorique du CNA à échelle R-2R
-----------------------------------------

Le montage à réaliser est le suivant.

.. figure:: ../figures/tp4_cna_r2r.png
   :width: 90%

   CNA 4 bits à échelle R-2R. Les interrupteurs :math:`a_0` à :math:`a_3`
   relient les points P à :math:`V_{ref}` ; une résistance :math:`R'` relie
   chaque point P à la masse.

1. Quel est le seul élément actif du montage ? De quoi est constituée la
   partie numérique ?
2. C'est un CNA à :math:`n` bits. Combien vaut :math:`n` ?
3. Rappelez, d'après le cours ou le TD, l'expression de :math:`V_S` en
   fonction des états (1 ou 0) des interrupteurs :math:`a_0`,
   :math:`a_1`, :math:`a_2` et :math:`a_3`. Pour :math:`V_{ref}` donné,
   quelle est la plage théorique des valeurs de :math:`V_S` ? Quelle est la
   résolution de la conversion ?
4. Ce montage diffère légèrement de celui du cours ou du TD. Que vaut
   :math:`V_P`, le potentiel au point P, quand l'interrupteur :math:`a_0`
   est fermé ? Que vaut :math:`V_P`, en fonction de :math:`R`,
   :math:`R'` et :math:`V_L`, quand il est ouvert ? Que dire de
   :math:`V_L - V_P` lorsque :math:`R' \ll R` ? Peut-on choisir
   :math:`R' = 0` ? En pratique, quelle différence y a-t-il entre ce
   montage et celui du TD, du point de vue des interrupteurs ?

2 · Câblage du TL081
--------------------

1. Quelle est la fonction de ce composant ? Comment faut-il l'alimenter ?
2. Câblez-le sur la platine en réservant deux lignes pour l'alimentation et
   une troisième pour la masse.
3. Quelle précaution prendre entre le point milieu de l'alimentation
   symétrique et la masse du schéma ?
4. Quelle valeur :math:`V_{ref}` ne doit-elle pas dépasser pour ne pas
   saturer le composant ?
5. Câblez le montage avec la série d'interrupteurs. Prenez
   :math:`R' \approx 100\ \Omega` et :math:`R` de l'ordre de 100 kΩ
   (300 kΩ au maximum). Ordonnez proprement le montage et espacez les
   résistances pour éviter tout contact entre pattes voisines.
6. Mesurez au multimètre la tension de sortie :math:`V_S` pour chacun des
   nombres binaires codés. Reportez les résultats dans un tableau, puis
   sur un graphique.
7. Le CNA est-il linéaire ? Pour argumenter, calculez la résolution moyenne
   :math:`\bar r` et l'écart type autour de cette valeur :

   .. math::

      \sigma = \sqrt{\frac{1}{n}\sum_{i=1}^{n} \left(r_i - \bar r\right)^2}.
