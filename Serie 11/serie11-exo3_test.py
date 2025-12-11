# Programme initial (à analyser)

score_joueur1 = 0
score_joueur2 = 0

def ajouter_points_j1(points):
    global score_joueur1
    score_joueur1 += points

def ajouter_points_j2(points):
    global score_joueur2
    score_joueur2 += points

def afficher_scores():
    print("Joueur 1 :", score_joueur1)
    print("Joueur 2 :", score_joueur2)

# Scénario de jeu
ajouter_points_j1(10)
ajouter_points_j2(5)
ajouter_points_j1(7)
afficher_scores()

# PROBLÈMES AVEC LES VARIABLES GLOBALES :

# - Lisibilité faible : on doit parcourir tout le code pour comprendre qui modifie quoi.
# - Testabilité mauvaise : on ne peut pas tester une fonction indépendamment, car son
#   résultat dépend d'une variable globale et non de ses paramètres.
# - Difficulté d'évolution : si on veut ajouter un troisième joueur, il faut dupliquer
#   les fonctions et les variables, ce qui rend le code plus complexe et répétitif.
