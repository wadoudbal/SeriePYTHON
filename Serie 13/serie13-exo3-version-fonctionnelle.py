# VERSION 1 : FONCTIONNELLE


def creer_panier():
    return []

def ajouter_article(panier, article):
    panier.append(article)

def total_articles(panier):
    return len(panier)


if __name__ == "__main__":
    panier = creer_panier()

    ajouter_article(panier, "Clavier")
    ajouter_article(panier, "Souris")
    ajouter_article(panier, "Écran")

    print("Contenu du panier :", panier)
    print("Nombre total d'articles :", total_articles(panier))
