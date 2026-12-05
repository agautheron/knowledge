Atelier : une comparaison complète
==================================

Ce chapitre assemble les précédents en une procédure, fournit les scripts
complets et un tableau de dépannage. Les scripts reposent sur [redbirdpy]_,
[Redbird]_, [pmcx]_ et [MCXdoc]_.

Procédure
---------

1. **Une seule définition du problème.** Un fichier (ou une cellule) fixe
   la taille de la grille, le pas, :math:`\mu_a`, :math:`\mu_s'`,
   :math:`g`, :math:`n`, les positions des sources et des détecteurs. Les
   configurations MCX et Redbird en sont **dérivées**, jamais recopiées.
2. **Maillage sur la grille** (``grille_tetra``) et ``issrcfrom0 = 1``.
3. **Cas test simple d'abord** : milieu homogène, :math:`n = 1`, une source,
   des détecteurs de 5 à 25 mm. Comparer Redbird à la solution analytique
   semi-infinie *évaluée au même point*. Puis MCX à la même solution.
4. **Indice réel** : :math:`n = 1.37`, ``isreflect = 1``. Refaire la
   comparaison.
5. **Grandeurs de détecteur** : réflectance MCX (``cwdref``) contre
   :math:`\phi(z{=}0)/(2A)` de Redbird.
6. **Temps et fréquence** : ``tend`` long, portes fines, TPSF puis FD par
   transformée de Fourier des temps de vol.
7. **Jacobiens** : règle de somme dans chaque code, puis forme, puis
   ordre des paires avec deux sources et trois détecteurs.
8. **Seulement ensuite** : hétérogénéités, géométrie réelle, plusieurs
   longueurs d'onde.

À chaque étape, tracez des **rapports** (MCX/Redbird) en fonction de la
distance, pas des courbes superposées en échelle logarithmique : un
facteur 1.3 est invisible sur six décades.

Scripts
-------

Régime continu
~~~~~~~~~~~~~~

.. tab:: Python

   .. literalinclude:: scripts/compare_cw.py
      :language: python

.. tab:: MATLAB

   .. literalinclude:: scripts/compare_cw.m
      :language: matlab

Sur une grille 60 × 60 × 30, la partie Redbird affiche (rapports à la
solution semi-infinie) :

.. code-block:: text

    rho   det_RB/ana(l_tr)   R_RB/Kienle
      5      1.009             1.171
     10      0.951             1.012
     15      0.951             0.984
     20      0.954             0.975
     25      0.927             0.942

Le premier rapport compare deux fluences à :math:`z = \ell_{tr}` : l'écart
de 5 % vient de la discrétisation (éléments de 1 mm) et, à 25 mm, de la
taille finie du domaine. Le second compare deux estimateurs de la
réflectance : ils diffèrent près de la source (chapitre 4).

Temps et fréquence
~~~~~~~~~~~~~~~~~~

.. tab:: Python

   .. literalinclude:: scripts/compare_temporel.py
      :language: python

.. tab:: MATLAB

   .. literalinclude:: scripts/compare_temporel.m
      :language: matlab

Sortie de la partie Redbird (grille 50 × 50 × 25, pas de 20 ps) :

.. code-block:: text

   pic Redbird / pic analytique : [0.972 0.957 0.959]
   instant du pic (ns), Redbird : [0.14 0.28 0.42]  analytique : [0.14 0.26 0.42]
   |FD direct| / |TF(TPSF)| : [1. 1. 1.]
   phase (deg), direct : [ 9.94 16.16 22.19]  TF : [ 9.94 16.16 22.19]

La transformée de Fourier de la TPSF redonne **exactement** la solution
fréquentielle : c'est la vérification à faire sur MCX, dont on ne peut
tirer la FD qu'à partir des temps de vol.

Jacobiens
~~~~~~~~~

.. tab:: Python

   .. literalinclude:: scripts/compare_jacobien.py
      :language: python

.. tab:: MATLAB

   .. literalinclude:: scripts/compare_jacobien.m
      :language: matlab

.. note::

   Les parties MCX de ces scripts n'ont pas pu être exécutées (pas de GPU
   lors de la rédaction). Elles suivent la documentation de ``pmcx`` et
   ``mcxlab`` ; adaptez au besoin les noms de champs à votre version
   (``res["flux"]``, ``res["detp"]``, ``res["seeds"]`` en Python ;
   ``flux.data``, ``detp``, ``seeds.data`` en MATLAB).

Tableau de dépannage
--------------------

.. list-table::
   :header-rows: 1
   :widths: 35 40 25

   * - Symptôme
     - Cause probable
     - Chapitre
   * - Rapport MCX/Redbird qui croît ou décroît exponentiellement avec
       :math:`\rho`
     - :math:`\mu_s` et :math:`\mu_s'` confondus ; :math:`\mu_a` différent ;
       mauvais :math:`g`
     - :doc:`01_conventions`
   * - Rapport constant voisin de 0.1 à 0.2 (ou 5 à 10)
     - réflectance comparée à une fluence
     - :doc:`04_detecteurs`
   * - Rapport constant de 0.65 à 0.9
     - fluence lue à :math:`z = 0` d'un côté, à :math:`\ell_{tr}` de
       l'autre ; voxel de surface centré à 0.5 mm
     - :doc:`02_cw`, :doc:`04_detecteurs`
   * - Écart de plusieurs dizaines de % qui disparaît avec :math:`n = 1`
     - ``isreflect = 0`` dans MCX
     - :doc:`01_conventions`
   * - Bon accord sauf près de la source
     - limite de la diffusion (normal)
     - :doc:`02_cw`
   * - Accord qui se dégrade vers les bords
     - domaine trop petit
     - :doc:`02_cw`
   * - MCX trop faible loin de la source, surtout à faible :math:`\mu_a`
     - ``tend`` trop court
     - :doc:`03_temporel`
   * - TPSF décalée d'une demi-porte
     - temps des portes pris au début au lieu du centre
     - :doc:`03_temporel`
   * - Pic de la TPSF trop tôt ou trop tard
     - indice :math:`n` différent dans les deux codes
     - :doc:`03_temporel`
   * - Phase de signe opposé
     - convention :math:`e^{+i\omega t}` contre :math:`e^{-i\omega t}`
     - :doc:`03_temporel`
   * - Écart de position d'un voxel
     - ``issrcfrom0`` oublié
     - :doc:`01_conventions`
   * - Jacobiens de même forme, valeurs × facteur constant
     - normalisation (:math:`M`, volume des cellules)
     - :doc:`05_jacobiens`
   * - Jacobiens corrects pour une paire, faux pour les autres
     - ordre des paires
     - :doc:`05_jacobiens`
   * - Écart qui ne diminue pas avec le nombre de photons
     - écart systématique, pas statistique : chercher une convention
     - :doc:`02_cw`

Liste de contrôle
-----------------

Avant d'annoncer un écart entre MCX et Redbird :

- ☐ propriétés optiques dérivées d'une seule définition ; :math:`\mu_s =
  \mu_s'/(1-g)` pour MCX ;
- ☐ même indice :math:`n` ; ``isreflect = 1`` si :math:`n \neq 1` ;
- ☐ ``issrcfrom0 = 1`` et maillage sur la grille ;
- ☐ même point de lecture et même grandeur (fluence ou réflectance) ;
- ☐ comparaison à plus de 5 :math:`\ell_{tr}` de la source et loin des
  bords ;
- ☐ ``tend`` suffisant (fraction perdue < 0.1 %) ;
- ☐ incertitude Monte Carlo estimée (deux germes différents) ;
- ☐ règle de somme vérifiée pour les jacobiens ;
- ☐ ordre des paires lu dans ``sd`` et testé avec plusieurs sources et
  détecteurs.
