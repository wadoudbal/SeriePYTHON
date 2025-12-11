# Exercice 2 – Dataclass LigneFacture & calcul automatique


from dataclasses import dataclass, field
from serie14_exo1 import Produit   # Import de l'exercice précédent


@dataclass
class LigneFacture:
    produit: Produit
    quantite: int

    total_ht: float = field(init=False)
    total_ttc: float = field(init=False)

    def __post_init__(self):
        # Vérification métier : quantité > 0
        if self.quantite <= 0:
            raise ValueError("La quantité doit être strictement positive")

        # Calcul des totaux
        self.total_ht = self.quantite * self.produit.prix_ht
        self.total_ttc = self.quantite * self.produit.prix_ttc()

    def __str__(self):
        return (
            f"{self.quantite} x {self.produit.nom} – "
            f"{self.total_ht:.2f} € HT – {self.total_ttc:.2f} € TTC"
        )


# TESTS DANS LE MAIN

if __name__ == "__main__":

    print("\n--- Création de Produits depuis serie14_exo1 ---")
    p1 = Produit("Clavier", 50)
    p2 = Produit(" Souris  ", 25.5)
    p3 = Produit("Écran", 150, taux_tva=0.1)

    print(p1)
    print(p2)
    print(p3)

    print("\n--- Création des lignes de facture ---")

    l1 = LigneFacture(p1, 2)
    l2 = LigneFacture(p2, 3)
    l3 = LigneFacture(p3, 1)

    print(l1)
    print(l2)
    print(l3)

    print("\n--- Test d'une quantité invalide ---")
    try:
        LigneFacture(p1, 0)  # quantité invalide
    except ValueError as e:
        print("Erreur capturée :", e)
