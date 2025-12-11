# VERSION 2 : ORIENTÉE OBJET


class Panier:
    def __init__(self):
        # Liste propre à chaque instance
        self.articles = []

    def ajouter_article(self, article):
        # self représente l'objet (le panier) qui appelle la méthode
        self.articles.append(article)

    def total_articles(self):
        return len(self.articles)


if __name__ == "__main__":
    # Deux paniers indépendants
    panier_alice = Panier()
    panier_bob = Panier()

    # Alice ajoute des articles
    panier_alice.ajouter_article("Clavier")
    panier_alice.ajouter_article("Souris")

    # Bob ajoute d'autres articles
    panier_bob.ajouter_article("Casque")

    print("Panier Alice :", panier_alice.articles)
    print("Total Alice :", panier_alice.total_articles())

    print("Panier Bob :", panier_bob.articles)
    print("Total Bob :", panier_bob.total_articles())

    # On voit que les deux paniers sont indépendants
