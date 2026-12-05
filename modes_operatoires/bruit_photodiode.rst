Caractérisation du bruit d'une photodiode et de son amplificateur
=================================================================

Objet
-----

Mesurer le bruit d'un récepteur à photodiode suivi d'un amplificateur
transimpédance (TIA) : plancher de la chaîne d'acquisition, densité
spectrale d'obscurité, bruit de grenaille, stabilité. Les modèles de bruit
sont exposés au :doc:`chapitre 3 </bruit_acquisition/03_photodiodes>` du
cours sur le bruit.

Principe
--------

Pour un récepteur à photodiode, l'équivalent de la caméra est
l'enregistrement de la tension de sortie avec une carte d'acquisition ou
un oscilloscope. On compare la densité spectrale mesurée aux bruits
attendus : Johnson de la résistance de contre-réaction :math:`R_f`, bruit
de l'amplificateur, bruit de grenaille :math:`2qI_{ph}`.

Matériel
--------

- Le récepteur (photodiode et TIA), son alimentation, idéalement sur
  batterie.
- Une carte d'acquisition ou un oscilloscope avec un filtre
  anti-repliement, des câbles blindés courts.
- Une LED alimentée en courant constant et des densités neutres.
- Un cache opaque pour la photodiode.

Sécurité
--------

- Sans risque particulier aux niveaux utilisés ; respecter la tension
  d'alimentation maximale du TIA et ne pas polariser la photodiode en
  direct.

Mode opératoire
---------------

1. **Plancher de l'acquisition.** Court-circuiter l'entrée de la carte et
   enregistrer : c'est le bruit propre de la chaîne de mesure, qui doit
   rester inférieur à celui du récepteur.
2. **Obscurité.** Photodiode masquée, enregistrer quelques secondes à
   haute fréquence d'échantillonnage (au moins deux fois la bande passante
   du TIA, avec un filtre anti-repliement). Comparer la densité spectrale
   au bruit de Johnson de :math:`R_f` et au bruit en :math:`e_n C`
   attendu. Repérer les raies à 50 Hz et à leurs harmoniques.
3. **Bruit de grenaille.** Pour plusieurs photocourants (densités neutres
   ou courant de LED), mesurer le niveau du plateau blanc. Le carré de la
   densité en courant doit croître linéairement avec :math:`I_{ph}`, avec
   une pente :math:`2q` : c'est la « courbe de transfert » de la
   photodiode, qui vérifie la valeur de :math:`R_f` et le gain de la
   chaîne.
4. **Stabilité.** Enregistrer longtemps (au moins dix fois le temps de
   mesure envisagé) à éclairement constant, et calculer la déviation
   d'Allan : on en déduit le temps d'intégration optimal et la période de
   recalibrage.

Conseils : alimenter le récepteur sur batterie pour isoler l'influence du
secteur, utiliser des câbles blindés courts, éviter les boucles de masse.

Analyse
-------

.. tab:: Python

   :download:`psd_allan.py <scripts/psd_allan.py>`

   .. literalinclude:: scripts/psd_allan.py
      :language: python

.. tab:: MATLAB

   :download:`psd_allan.m <scripts/psd_allan.m>`

   .. literalinclude:: scripts/psd_allan.m
      :language: matlab

Critères d'acceptation
----------------------

- Plancher de la chaîne d'acquisition au moins trois fois inférieur au
  bruit d'obscurité du récepteur.
- Plateau blanc d'obscurité à moins de 20 % du bruit attendu (Johnson de
  :math:`R_f` et amplificateur).
- Pente de la courbe :math:`S_I(I_{ph})` égale à :math:`2q` à 10 % près.
- Raies du secteur identifiées et hors de la bande de mesure, ou
  filtrées.

Fiche de résultats
------------------

.. list-table::
   :header-rows: 1
   :widths: 50 25 25

   * - Grandeur
     - Valeur
     - Unité
   * - Plancher de la chaîne d'acquisition
     -
     - V/√Hz
   * - Bruit d'obscurité ramené en courant (plateau)
     -
     - A/√Hz
   * - NEP
     -
     - W/√Hz
   * - Pente :math:`S_I / I_{ph}` (attendu :math:`2q`)
     -
     - C
   * - Temps d'intégration optimal (Allan)
     -
     - s
