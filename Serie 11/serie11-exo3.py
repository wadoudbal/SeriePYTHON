def ajouter_points(scores, nom_joueur, points):
    # On retourne un nouveau dictionnaire mis à jour
    scores[nom_joueur] += points
    return scores


def afficher_scores(scores):
    print("Joueur 1 :", scores["joueur1"])
    print("Joueur 2 :", scores["joueur2"])


#  Scénario de jeu 
scores = {
    "joueur1": 0,
    "joueur2": 0,
}

scores = ajouter_points(scores, "joueur1", 10)
scores = ajouter_points(scores, "joueur2", 5)
scores = ajouter_points(scores, "joueur1", 7)

afficher_scores(scores)

# Ce code est plus évolutif car il ne dépend plus de variables globales.
# Les scores sont stockés dans un dictionnaire passé explicitement aux fonctions,
# ce qui rend les fonctions indépendantes, testables et réutilisables.
# Pour ajouter un troisième joueur, il suffit d'ajouter une nouvelle clé dans
# le dictionnaire (ex : "joueur3": 0) sans réécrire ou dupliquer des fonctions.

