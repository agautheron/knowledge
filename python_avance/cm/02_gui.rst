Partie 2 · Interfaces graphiques avec Qt
========================================

.. admonition:: Objectifs
   :class: objectives

   - Choisir un outil de visualisation ou d'interface graphique selon le
     besoin.
   - Construire une fenêtre Qt à partir de widgets et de layouts.
   - Connecter signaux et slots pour réagir aux actions de l'utilisateur.
   - Dessiner, gérer le clavier et la souris, et animer avec un timer.

Diapositives du cours : `diapositives <../slides/gui/index.html>`__.

Choisir un outil
----------------

On crée une interface graphique ou une visualisation interactive pour un
besoin métier, l'analyse de données ou la supervision. Trois grandes
familles d'outils existent :

.. list-table::
   :header-rows: 1

   * - Famille
     - Points forts
     - Limites
     - Usage
   * - visualisation simple (tracés depuis les DataFrames)
     - très facile, idéal pour explorer
     - peu interactif
     - analyses rapides, science des données
   * - tableau de bord (dashboard)
     - très interactif, temps réel, extensible
     - nécessite un serveur
     - supervision, tableaux de bord
   * - application graphique complète (Qt)
     - très puissante, nombreux widgets, rendu professionnel
     - développement plus long, apprentissage plus long
     - applications de bureau avancées

**Qt** est une bibliothèque de classes C++ multiplateforme et libre (licence
LGPL), qui fournit notamment des composants graphiques appelés **widgets**.
**PyQt** et **PySide** en sont des liaisons (*bindings*) Python ; PyQt n'est
pas gratuit pour un usage commercial. Les alternatives en Python sont Tk
(intégré au langage) et wxPython.

Première fenêtre
----------------

.. code-block:: python

   import sys
   from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton


   class MaFenetre(QMainWindow):
       def __init__(self):
           super().__init__()
           self.setWindowTitle("PyQt")
           self.setCentralWidget(QPushButton("Hello!"))


   def main():
       app = QApplication(sys.argv)
       fenetre = MaFenetre()
       fenetre.show()
       app.exec()


   if __name__ == "__main__":
       main()

Deux points clés : l'application tourne dans une **boucle d'événements**
(``app.exec()``), et chaque élément graphique **hérite de** ``QWidget``.
Une ``QMainWindow`` comprend une barre de menus, une barre d'outils, une
barre d'état et un **widget central**, prédéfini ou personnalisé.

Widgets
-------

Qt fournit de nombreux widgets classiques : ``QPushButton``,
``QCheckBox``, ``QRadioButton``, ``QLabel``, ``QLineEdit``, ``QComboBox``,
``QSpinBox``, ``QSlider``, ``QDial``, ``QProgressBar``, ``QDateEdit``,
``QCalendarWidget``, ``QTabWidget``, ``QTableWidget``, ``QGroupBox``…
La documentation de Qt donne pour chacun ses constructeurs, méthodes,
signaux et slots. On compose un **widget personnalisé** en dérivant
``QWidget``.

Les **layouts** placent les widgets automatiquement et sont à privilégier
sur le placement absolu (``setGeometry``) :

- ``QHBoxLayout`` et ``QVBoxLayout`` : alignement horizontal ou vertical ;
- ``QGridLayout`` : grille ;
- ``QFormLayout`` : formulaire (libellé et champ).

Les layouts s'imbriquent (``addLayout``) pour construire des interfaces
complexes.

D'autres composants complètent la panoplie : boîtes de dialogue
(``QMessageBox``, ``QInputDialog``, ``QFileDialog``), conteneurs
(``QStackedLayout``), barres d'outils et d'état (``QToolBar``,
``QStatusBar``), vues de données (``QListView``, ``QTreeView``,
``QTableView``), menus (``menuBar().addMenu()`` et ``QAction``).

Signaux et slots
----------------

Un widget émet un **signal** lorsqu'un événement survient ; on le connecte à
une fonction de rappel (**slot**) :

.. code-block:: python

   self.bouton = QPushButton("Click", self)
   self.texte = QLineEdit(self)
   self.bouton.clicked.connect(self.on_bouton)

   def on_bouton(self):
       self.texte.setText("Button clicked!")

- On passe la fonction à ``connect`` **sans parenthèses** : on ne l'appelle
  pas, on la fournit.
- On crée les widgets comme **attributs** de la classe pour pouvoir les
  manipuler dans les méthodes.
- Un signal peut transporter une valeur : ``valueChanged(int)`` pour
  ``QSpinBox`` et ``QDial``, ``currentTextChanged(str)`` pour
  ``QComboBox``. Le slot doit alors accepter l'argument correspondant :

.. code-block:: python

   spin.valueChanged.connect(dial.setValue)
   dial.valueChanged.connect(spin.setValue)

Graphiques, dessin et interaction
---------------------------------

- **Matplotlib** s'intègre comme un widget grâce à ``FigureCanvasQTAgg``
  (module ``matplotlib.backends.backend_qt5agg``).
- **Dessiner** : on redéfinit ``paintEvent()`` et l'on dessine avec un
  ``QPainter`` (``drawText``, ``drawEllipse``, ``drawRect``,
  ``drawLine``, avec ``QPen``, ``QBrush`` et ``QFont``). On n'appelle
  jamais ``paintEvent()`` directement : on demande un rafraîchissement avec
  ``update()``.
- **Clavier et souris** : tout ``QWidget`` peut redéfinir
  ``keyPressEvent()`` et ``mousePressEvent()``.
- **Animer** : on utilise un ``QTimer`` dont le signal ``timeout`` appelle
  périodiquement une méthode de mise à jour, et **jamais une boucle**, qui
  bloquerait la boucle d'événements.

.. code-block:: python

   self.timer = QTimer()
   self.timer.timeout.connect(self.refresh)
   self.timer.start(100)

   def refresh(self):
       self.x += 1
       self.update()

.. admonition:: Exercice 2.1

   Créer une fenêtre contenant un ``QDial`` et un ``QSpinBox``
   synchronisés, et un bouton qui remet les deux à zéro. Disposer les
   widgets avec des layouts imbriqués.

.. admonition:: À retenir

   - Une application Qt est une boucle d'événements ; chaque élément
     graphique hérite de ``QWidget``.
   - Les layouts placent les widgets ; les signaux et slots relient les
     événements aux traitements.
   - On anime avec un ``QTimer`` et ``update()``, jamais avec une boucle.

Ressources : documentation de Qt 5 (https://doc.qt.io/qt-5/classes.html) et
de PyQt5 (https://www.riverbankcomputing.com/static/Docs/PyQt5/).
