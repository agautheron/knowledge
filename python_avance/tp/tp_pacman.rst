TP · Mini Pacman
================

.. admonition:: Objectifs
   :class: objectives

   - Mettre en pratique classes, méthodes spéciales et héritage.
   - Tester les classes au fur et à mesure du développement.
   - Construire une interface Qt selon l'architecture modèle-vue-contrôleur.

Le TP construit progressivement un mini jeu de Pacman, d'abord en console
puis avec une interface Qt. Des fichiers de départ (``model.py``,
``view.py``, ``game.py``, puis ``controler.py``) sont fournis.

.. important::

   Testez vos classes **pendant** le codage : écrivez une fonction de test
   dès le début et vérifiez chaque fonctionnalité dès qu'elle est
   implémentée.

Partie 1 · Modèle et jeu en console
-----------------------------------

Dans ``model.py`` :

1. Compléter la classe ``Point`` : attributs entiers ``x`` et ``y``,
   méthode ``__repr__``, addition (``__add__``) et comparaison
   (``__eq__``) de deux points. Avant d'implémenter ``__eq__``, observer le
   résultat de la comparaison de deux points ; analyser aussi ce que fait
   ``p2 = p1``.
2. Compléter la classe ``Entity`` : position courante et position
   précédente (des ``Point``), nom, méthode ``__repr__``, et méthode
   ``move()`` qui déplace l'entité d'une case au hasard (diagonales
   autorisées) sans rester sur place, sans revenir à la position précédente
   et sans sortir du cadre ``(xmin, ymin, xmax, ymax)``.

Dans ``game.py`` :

3. Créer un plateau (``Board``) de dimensions ``w`` × ``h`` et trois
   entités nommées d'une seule lettre, placées dans trois coins.
4. Afficher le plateau, puis, dans la boucle de jeu, déplacer chaque entité
   et réafficher.

Partie 2 · Héritage
-------------------

5. Créer une classe ``Pacman`` dérivée de ``Entity``, dont la méthode
   ``move()`` reçoit la liste des entités à pourchasser, se dirige d'une
   case vers la plus proche, et renvoie l'entité dévorée lorsqu'elle
   l'atteint (``None`` sinon).
6. Placer Pacman dans le quatrième coin, retirer les entités dévorées et
   arrêter la boucle lorsqu'il n'en reste plus.
7. Pour aller plus loin : dériver une ``TeleportableEntity`` capable de se
   téléporter n'importe où dans le plateau.

Partie 3 · Interface Qt (MVC)
-----------------------------

8. **Vue** : construire le panneau de paramètres (``PacmanParams``) avec
   des ``QSpinBox`` pour les dimensions du plateau et le nombre de
   fantômes, disposés par un ``QFormLayout``, et des boutons *Start* et
   *Stop*.
9. **Contrôleur** : dans ``PacmanControler``, créer un ``QTimer`` connecté
   à ``next()`` ; ``start()`` crée les fantômes et Pacman à des positions
   aléatoires et démarre le timer ; ``stop()`` l'arrête.
10. **Scène** : dessiner le plateau (fond gris, contours noirs), les
    fantômes (disques rouges) et Pacman (disque jaune).
11. Compléter ``next()`` : déplacer les entités, supprimer les fantômes
    mangés, arrêter le timer en fin de partie et avertir les vues.
12. Interaction : téléporter Pacman sur la case cliquée
    (``mousePressEvent``), mettre le jeu en pause avec la touche P
    (``keyPressEvent``).

Vérifier le déplacement des entités, la disparition des fantômes mangés, la
fin de partie et le redémarrage avec de nouveaux paramètres.

Pour aller plus loin : adapter la taille des cases à la fenêtre, afficher
« Game Over », afficher le nombre de fantômes restants, régler la vitesse du
jeu en cours de partie (``setInterval``).
