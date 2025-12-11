class Produit:
    # Attribut de classe : partagé par toutes les instances
    taux_tva = 0.2

    def __init__(self, nom, prix_ht):
        if prix_ht < 0:
            raise ValueError("Le prix HT doit être positif")

        self.nom = nom          # attribut d’instance
        self.prix_ht = prix_ht  # attribut d’instance

    def prix_ttc(self):
        """Calcule le prix TTC en utilisant l'attribut de classe taux_tva"""
        return self.prix_ht * (1 + Produit.taux_tva)


if __name__ == "__main__":
    # Création de deux produits
    p1 = Produit("Chaussures", 50)
    p2 = Produit("T-shirt", 20)

    print("=== Avant modification de la TVA ===")
    print(f"{p1.nom} - HT: {p1.prix_ht} € - TTC: {p1.prix_ttc()} €")
    print(f"{p2.nom} - HT: {p2.prix_ht} € - TTC: {p2.prix_ttc()} €")
    print("taux_tva (classe) :", Produit.taux_tva)
    print("taux_tva (instance p1) :", p1.taux_tva)

    # Modification de l'attribut de classe
    Produit.taux_tva = 0.1

    print("\n=== Après modification de la TVA ===")
    print(f"{p1.nom} - HT: {p1.prix_ht} € - TTC: {p1.prix_ttc()} €")
    print(f"{p2.nom} - HT: {p2.prix_ht} € - TTC: {p2.prix_ttc()} €")
    print("taux_tva (classe) :", Produit.taux_tva)
    print("taux_tva (instance p1) :", p1.taux_tva)

    print("\nConclusion : changer l'attribut de classe affecte toutes les instances.")
