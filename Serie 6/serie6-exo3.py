class Produit:
    def __init__(self, nom: str, prix_ht: float, stock: int):
        self.nom = nom
        self.prix_ht = prix_ht
        self.stock = stock

    def prix_ttc(self, taux_tva: float) -> float:
        """Retourne le prix TTC du produit."""
        return self.prix_ht * (1 + taux_tva)

    def valeur_stock_ttc(self, taux_tva: float) -> float:
        """Retourne la valeur totale du stock TTC pour ce produit."""
        return self.prix_ttc(taux_tva) * self.stock


if __name__ == "__main__":
    # --- Création des produits ---
    p1 = Produit("Clavier mécanique", 49.99, 10)
    p2 = Produit("Souris gaming", 29.99, 25)
    p3 = Produit("Écran 24 pouces", 129.90, 5)

    # Liste catalogue
    catalogue = [p1, p2, p3]

    # TVA
    TAUX_TVA = 0.20   # 20%

    # Affichage des infos des produits
    total_general = 0

    print("=== Catalogue des produits ===\n")

    for produit in catalogue:
        prix_ttc = produit.prix_ttc(TAUX_TVA)
        valeur_ttc = produit.valeur_stock_ttc(TAUX_TVA)
        total_general += valeur_ttc

        print(f"Produit : {produit.nom}")
        print(f"  Prix HT : {produit.prix_ht} €")
        print(f"  Prix TTC : {prix_ttc:.2f} €")
        print(f"  Stock : {produit.stock}")
        print(f"  Valeur du stock TTC : {valeur_ttc:.2f} €")
        print("-" * 40)

    print(f"\nValeur totale du stock TTC : {total_general:.2f} €")
