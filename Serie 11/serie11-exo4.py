class ScoreBoard:
    def __init__(self):
        # Dictionnaire contenant {nom_joueur: score}
        self.scores = {}

    def ajouter_points(self, nom_joueur, points):
        # Si le joueur n'existe pas, on l'initialise à 0
        if nom_joueur not in self.scores:
            self.scores[nom_joueur] = 0
        # On met à jour son score
        self.scores[nom_joueur] += points

    def afficher(self):
        print("=== Tableau des scores ===")
        for joueur, score in self.scores.items():
            print(f"{joueur} : {score}")
        print("===========================")


if __name__ == "__main__":
    # Scénario de test
    sb = ScoreBoard()

    sb.ajouter_points("joueur1", 10)
    sb.ajouter_points("joueur2", 5)
    sb.ajouter_points("invité", 12)

    sb.afficher()


# """
# COMMENTAIRE :
# L'utilisation d'une classe est plus claire que des variables globales
# (score_joueur1, score_joueur2, etc.) car :

# - Les données sont regroupées dans un seul objet (self.scores),
#   ce qui évite la dispersion des variables dans tout le fichier.
# - Les méthodes ajouter_points et afficher sont liées à l'objet ScoreBoard,
#   ce qui rend le code cohérent et facile à comprendre.
# - Le programme devient évolutif : ajouter un nouveau joueur ne nécessite
#   aucune modification du code, juste un appel à ajouter_points().
# - Le code est plus propre, mieux organisé et plus facile à tester.
# """
