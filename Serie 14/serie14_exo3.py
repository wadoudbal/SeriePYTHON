from dataclasses import dataclass

@dataclass
class Produit:
    nom: str
    prix_ht: float
    quantite: int


    # MÉTHODES STATIQUES
    
    @staticmethod
    def est_prix_valide(prix: float) -> bool:
        """Vérifie qu'un prix est positif."""
        return prix >= 0

    @staticmethod
    def format_euro(montant: float) -> str:
        """Formatte un montant en euros : 12.50 €"""
        return f"{montant:.2f} €"

    
    # VALIDATION AUTOMATIQUE
    
    def __post_init__(self):
        if not Produit.est_prix_valide(self.prix_ht):
            raise ValueError("Le prix doit être positif.")
        if self.quantite < 0:
            raise ValueError("La quantité doit être positive.")

    
    # AFFICHAGE
    
    def __str__(self):
        prix_formatte = Produit.format_euro(self.prix_ht)
        total_formatte = Produit.format_euro(self.prix_ht * self.quantite)
        return f"{self.nom} - Prix : {prix_formatte} - Qté : {self.quantite} - Total : {total_formatte}"



#                    PROGRAMME PRINCIPAL

if __name__ == "__main__":

    # Tests des produits
    p1 = Produit("Clavier", 29.99, 2)
    p2 = Produit("Souris", 10, 5)
    p3 = Produit("Écran", 150.456, 1)

    print(p1)
    print(p2)
    print(p3)

    # Tests directs des méthodes statiques
    print(Produit.est_prix_valide(10))        # True
    print(Produit.est_prix_valide(-5))        # False
    print(Produit.format_euro(123.456))       # "123.46 €"
