class StockProduit:
    def __init__(self, nom, stock_initial=0):
        if stock_initial < 0:
            raise ValueError("Le stock initial doit être positif")

        self.nom = nom
        self._stock = stock_initial  # attribut interne (encapsulé)

    def ajouter(self, qte):
        """Ajoute une quantité au stock"""
        if qte <= 0:
            raise ValueError("La quantité ajoutée doit être positive")
        self._stock += qte

    def retirer(self, qte):
        """Retire une quantité du stock en garantissant la cohérence"""
        if qte < 0:
            raise ValueError("La quantité retirée doit être positive")

        if qte > self._stock:
            raise ValueError("Stock insuffisant : impossible de retirer plus que le stock disponible")

        self._stock -= qte

    def afficher_stock(self):
        print(f"Produit : {self.nom} | Stock actuel : {self._stock}")


if __name__ == "__main__":
    # Création d'un produit avec 10 en stock
    p = StockProduit("Clavier", 10)

    print("=== Scénario valide ===")
    p.afficher_stock()

    p.ajouter(5)
    p.afficher_stock()

    p.retirer(3)
    p.afficher_stock()

    print("\n=== Tentative de retrait invalide ===")
    try:
        p.retirer(50)  # trop retirer
    except ValueError as e:
        print("Erreur attrapée :", e)

    print("\n=== Tentative d'ajout invalide ===")
    try:
        p.ajouter(0)  # quantité nulle non autorisée
    except ValueError as e:
        print("Erreur attrapée :", e)

    print("\n=== Danger d'une mauvaise modification externe ===")
    
    # p._stock = -100
    # Cela contourne toutes les protections ! Le stock devient incohérent.
    # C'est exactement la raison pour laquelle on utilise l'encapsulation.
