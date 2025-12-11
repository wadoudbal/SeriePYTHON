
from dataclasses import dataclass, field
from typing import List

# --- Produit (de l'exercice 1/3) ---
@dataclass
class Produit:
    nom: str
    prix_ht: float
    taux_tva: float = 0.2 

    def __post_init__(self):
        self.nom = self.nom.strip()
        if not self.est_prix_valide(self.prix_ht):
            raise ValueError("Le prix HT doit être positif")
        if not (0 <= self.taux_tva <= 1):
            raise ValueError("Le taux de TVA doit être entre 0 et 1 (ex: 0.2 pour 20%)")

    def prix_ttc(self) -> float:
        return self.prix_ht * (1 + self.taux_tva)

    def __str__(self):
        return f"{self.nom} – {self.format_euro(self.prix_ht)} HT – {self.format_euro(self.prix_ttc())} TTC"

    # méthodes statiques
    @staticmethod
    def est_prix_valide(prix: float) -> bool:
        return prix >= 0

    @staticmethod
    def format_euro(montant: float) -> str:
        return f"{montant:.2f} €"

#  LigneFacture (exercice 2)
@dataclass
class LigneFacture:
    produit: Produit
    quantite: int
    total_ht: float = field(init=False)
    total_ttc: float = field(init=False)

    def __post_init__(self):
        if self.quantite <= 0:
            raise ValueError("La quantité doit être strictement positive")
        self.total_ht = self.quantite * self.produit.prix_ht
        self.total_ttc = self.quantite * self.produit.prix_ttc()

    def __str__(self):
        return f"{self.quantite} x {self.produit.nom} – {Produit.format_euro(self.total_ht)} HT – {Produit.format_euro(self.total_ttc)} TTC"

#  Facture complète 
@dataclass
class Facture:
    numero: int
    client: str
    lignes: List[LigneFacture]
    total_ht: float = field(init=False)
    total_ttc: float = field(init=False)

    def __post_init__(self):
        if not self.lignes:
            raise ValueError("La facture doit contenir au moins une ligne")
        self.recalculer_totaux()

    def recalculer_totaux(self):
        self.total_ht = sum(l.total_ht for l in self.lignes)
        self.total_ttc = sum(l.total_ttc for l in self.lignes)

    def ajouter_ligne(self, ligne: LigneFacture):
        self.lignes.append(ligne)
        self.recalculer_totaux()

    def __str__(self):
        texte = f"Facture n°{self.numero} – Client : {self.client}\n"
        for ligne in self.lignes:
            texte += str(ligne) + "\n"
        texte += f"TOTAL : {Produit.format_euro(self.total_ht)} HT – {Produit.format_euro(self.total_ttc)} TTC"
        return texte

# Bloc principal 
if __name__ == "__main__":
    # Création de produits
    p1 = Produit("Clavier", 29.99, 0.2)
    p2 = Produit("Souris", 10.0, 0.2)
    p3 = Produit("Écran", 150.456, 0.2)

    # Création de lignes de facture
    l1 = LigneFacture(p1, 2)
    l2 = LigneFacture(p2, 5)
    l3 = LigneFacture(p3, 1)

    # Création d'une facture
    facture = Facture(1, "Alice", [l1, l2, l3])
    print(facture)

    # Test ajout d'une ligne supplémentaire
    p4 = Produit("Casque", 50, 0.2)
    l4 = LigneFacture(p4, 3)
    facture.ajouter_ligne(l4)
    print("\nAprès ajout d'une ligne :")
    print(facture)

    # Test cas d'erreur : facture vide
    try:
        Facture(2, "Bob", [])
    except ValueError as e:
        print("\nErreur attendue :", e)
