Partie 1 · Programmation orientée objet en Python
=================================================

.. admonition:: Objectifs
   :class: objectives

   - Situer Python parmi les langages et les paradigmes de programmation.
   - Organiser un code en modules et en paquetages, et le tester avec
     ``pytest``.
   - Définir des classes, leurs méthodes spéciales, et utiliser l'héritage et
     le polymorphisme.
   - Structurer une application selon l'architecture modèle-vue-contrôleur.

Diapositives du cours : `diapositives <../slides/poo/index.html>`__.

Langages et paradigmes
----------------------

Les **langages compilés** (C, C++, Haskell…) sont traduits en code machine
avant l'exécution : ils donnent la maîtrise de la machine et des programmes
rapides. Les **langages interprétés** (Python, JavaScript, Lua, Ruby…) sont
traduits au fur et à mesure de l'exécution : plus lents, ils sont
productifs et adaptés au maquettage rapide.

.. list-table:: Principaux paradigmes de programmation
   :header-rows: 1
   :widths: 22 48 30

   * - Paradigme
     - Principe
     - Exemples de langages
   * - impératif
     - décrit les étapes à suivre pour obtenir le résultat
     - C, Pascal, Fortran
   * - procédural
     - organise le code en fonctions réutilisables
     - C, Ada, Python
   * - orienté objet
     - combine données et comportements dans des objets
     - Java, C++, C#, Python
   * - fonctionnel
     - fonctions pures, sans effets de bord
     - Haskell, Lisp, Scala, F#
   * - déclaratif
     - décrit le résultat attendu, pas les étapes
     - SQL, HTML, CSS
   * - logique
     - faits et règles logiques
     - Prolog
   * - événementiel
     - réagit à des événements (clics, signaux, messages)
     - JavaScript, Swift
   * - concurrent
     - exécute plusieurs tâches en parallèle ou de façon asynchrone
     - Go, Rust, Erlang, Python (``asyncio``)

Python est **multiparadigme**. Il s'exécute en **mode interactif** (console,
commandes une à une) ou en **mode fichier** (``python test.py``). La
documentation officielle (https://docs.python.org), en particulier le
*Tutorial* et la *Library Reference*, est l'outil de travail indispensable.

Rappels sur le langage
----------------------

- Un **itérable** se parcourt dans une boucle. Les fonctions ``iter()``,
  ``enumerate()`` et ``zip()`` renvoient des itérables ; ``next()`` donne
  l'élément suivant.
- Les **exceptions** gèrent les erreurs à l'exécution
  (``try``/``except``) ; ``raise`` lève une exception et ``assert expr``
  lève ``AssertionError`` si ``expr`` est fausse.

.. code-block:: python

   d = dict(zip(keys, values))
   for i, item in enumerate(items):
       print(f"{i}: {item}")

   try:
       1 / 0
   except ZeroDivisionError:
       print("Division by zero.")

.. admonition:: Exercice 1.1

   Demander à l'utilisateur de saisir un entier. Si la saisie est invalide,
   gérer l'exception et renvoyer −1. Commencer par identifier l'exception
   levée en faisant un essai sans bloc ``try``.

Modules et paquetages
---------------------

Un **module** est un fichier ``.py`` qui définit un espace de noms et
contient du code réutilisable. Un **paquetage** (*package*) est un dossier
de modules et de sous-paquetages (par exemple ``numpy/``). Ils se
réutilisent avec ``import`` :

.. code-block:: python

   import module
   import module as name
   from module import obj
   from module import obj as name

Un module bien structuré contient une docstring de description, ses imports,
ses fonctions et classes, puis une fonction de test exécutée seulement quand
le module est lancé directement :

.. code-block:: python

   """Module description."""
   import os
   import sys


   def myfunction(myarg):
       """Function description."""
       print(myarg)


   def mytest():
       myfunction("This is a test.")


   if __name__ == "__main__":
       mytest()

Lancé par ``python mymodule.py``, la condition est vraie et le test
s'exécute. Importé par ``import mymodule``, la condition est fausse : seules
les définitions sont chargées. ``sys.path`` donne la liste des dossiers où
Python cherche les modules.

.. admonition:: Exercice 1.2

   Importer le paquetage standard de gestion des dates et afficher l'heure
   courante. Saisir ensuite le module ci-dessus, l'exécuter dans une console
   système, puis l'importer dans une console Python. Que constatez-vous ?

Tests unitaires avec pytest
---------------------------

Les outils *xUnit* (JUnit, ``unittest``…) automatisent les tests unitaires,
garantissent la non-régression et améliorent la qualité du logiciel.
**pytest** (paquetage tiers, licence MIT) s'installe avec
``python -m pip install pytest`` et se lance simplement par ``pytest``
(``-q`` pour un rapport concis, ``-v`` pour un rapport détaillé, ``-rA`` pour
un résumé complet).

Les tests sont trouvés automatiquement :

- dans les fichiers ``test_*.py`` ou ``*_test.py`` ;
- ce sont les fonctions préfixées par ``test``, et les méthodes préfixées
  par ``test`` des classes préfixées par ``Test`` (sans ``__init__``).

Un test utilise simplement l'instruction ``assert`` :

.. code-block:: python

   def test_add():
       assert Point(1, 2) + Point(3, 4) == Point(4, 6)

.. admonition:: Exercice 1.3

   À partir d'un fichier ``animaux.py`` contenant des classes ``Animal`` et
   ``Chien`` incomplètes et des tests prédéfinis, modifier progressivement
   les classes jusqu'à ce que ``pytest -v animaux.py`` passe tous les tests.

Classes et objets
-----------------

.. admonition:: Objet et classe

   Un **objet** est un conteneur qui regroupe des **attributs** (données
   membres, qui décrivent son état) et des **méthodes** (fonctions membres,
   qui manipulent cet état). Il est créé (**instancié**) à partir d'un modèle,
   la **classe**, puis manipulé via son **interface publique**.

La programmation orientée objet (POO) structure un programme comme un
ensemble d'objets qui interagissent. Développer, c'est alors définir les
classes, instancier les objets et programmer leurs interactions.

Prenons l'exemple d'une simulation de robots autonomes sur un plateau, avec
deux équipes : une classe ``Robot`` (équipe, position, direction, méthode
``deplacer``), une classe ``Plateau`` (largeur, hauteur) et une classe
``Jeu`` (un plateau, une liste de robots, une méthode ``next``).

.. code-block:: python

   class Robot:
       def __init__(self, equipe, but, x=0, y=0):
           self.equipe = equipe
           self.but = but
           self.x = x
           self.y = y
           self.angle = 90 if but > 0 else -90

       def deplacer(self, autres_robots, xmax, ymax):
           pass


   class Plateau:
       def __init__(self, width, height):
           self.width = width
           self.height = height


   class Jeu:
       def __init__(self, width, height):
           self.plateau = Plateau(width, height)
           self.liste_robots = [Robot("R", width, 0, 0),
                                Robot("D", 0, width, 0)]

       def next(self):
           for robot in self.liste_robots:
               autres = [r for r in self.liste_robots if r is not robot]
               robot.deplacer(autres, self.plateau.width,
                              self.plateau.height)

Une méthode est définie dans le bloc de la classe et reçoit toujours l'objet
appelant comme premier argument, nommé ``self`` par convention. À l'appel,
cet argument est implicite : ``robot.deplacer(...)``. Le constructeur
``__init__`` initialise les attributs.

Méthodes spéciales
~~~~~~~~~~~~~~~~~~

Les méthodes encadrées de doubles soulignés donnent aux objets le
comportement des types natifs :

- ``__repr__`` : description complète de l'objet pour le développeur (à
  toujours définir) ; ``__str__`` : description lisible, appelée par
  ``print()``. ``__repr__`` remplace ``__str__`` si celle-ci n'est pas
  définie, et l'affichage d'un conteneur utilise ``__repr__``.
- ``__eq__``, ``__lt__``, ``__le__``, ``__gt__``, ``__ge__``, ``__ne__`` :
  comparaisons ;
- ``__add__``, ``__sub__``, ``__mul__`` : opérateurs arithmétiques.

.. code-block:: python

   class Point:
       def __init__(self, x, y):
           self.x = x
           self.y = y

       def __repr__(self):
           return f"Point({self.x}, {self.y})"

       def __eq__(self, other):
           return self.x == other.x and self.y == other.y

       def __add__(self, other):
           return Point(self.x + other.x, self.y + other.y)

.. important::

   L'affectation ``p2 = p1`` ne copie pas l'objet : elle crée une seconde
   **référence** vers le même objet. Utiliser le module ``copy`` pour
   copier.

.. admonition:: Exercice 1.4 · Classe ``Complexe``

   Écrire une classe représentant un nombre complexe, capable de renvoyer ses
   parties réelle et imaginaire, son module et son argument, de s'inverser et
   de s'ajouter un autre complexe ; définir ``__repr__``. Écrire une
   fonction de test dès le début et tester chaque fonctionnalité au fur et à
   mesure. Pour aller plus loin, définir les opérateurs ``+`` et ``*``.

Les quatre notions de la POO
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Notions clés

   - **Classes et instances** (les objets).
   - **Encapsulation** : les attributs ne doivent être lus ou modifiés que
     par la classe elle-même. En Python, un nom préfixé par ``__`` est
     privé ; ``property()`` implémente des accesseurs (*get*/*set*).
   - **Héritage** : une classe peut étendre une autre classe ; le
     constructeur parent s'appelle avec ``super().__init__(...)``.
   - **Polymorphisme** : un même code s'exécute sur des objets différents
     qui partagent une interface. En Python, il est implicite.

.. code-block:: python

   class RobotAlice(Robot):
       def deplacer(self, autres_robots, xmax, ymax):
           pass


   class RobotBob(Robot):
       def deplacer(self, autres_robots, xmax, ymax):
           pass

Pour comparer les stratégies d'Alice et de Bob, il suffit que ``Jeu``
instancie des ``RobotAlice`` et des ``RobotBob`` : le reste du programme ne
change pas.

.. admonition:: Exercice 1.5 · Figures géométriques

   Écrire une classe ``FigureGeometrique`` définissant l'interface
   ``perimetre()`` et ``surface()``, puis des classes ``Rectangle`` et
   ``Cercle`` qui en héritent, et une classe ``Carre`` qui hérite de
   ``Rectangle``. Stocker plusieurs figures dans une liste et afficher le
   nom, le périmètre et la surface de chacune dans une boucle, **sans
   tester leur type**.

Architecture modèle-vue-contrôleur
----------------------------------

L'architecture **MVC** sépare une application en trois rôles :

- le **modèle** : le cœur algorithmique et les données ;
- la **vue** : l'interface graphique ou console ;
- le **contrôleur** : l'intermédiaire, qui reçoit les actions de
  l'utilisateur, agit sur le modèle et demande aux vues de se mettre à jour.

Un contrôleur de base tient la liste de ses vues abonnées et les avertit :

.. code-block:: python

   class ControllerBase:
       def __init__(self):
           self.clients = []

       def inscrire(self, client):
           self.clients.append(client)

       def avertir(self):
           for client in self.clients:
               client.rafraichir()

.. admonition:: À retenir

   - La POO structure un programme comme un ensemble d'objets ; classes,
     encapsulation, héritage et polymorphisme en sont les notions clés.
   - Les méthodes spéciales donnent aux objets le comportement des types
     natifs.
   - Les tests unitaires automatisent la vérification et la non-régression.
   - La POO facilite la réutilisation d'une chaîne de traitement de données.
