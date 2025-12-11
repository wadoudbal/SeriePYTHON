# Exercice 1 – Dataclass Produit avec __post_init__ & __str__

from dataclasses import dataclass

@dataclass
class Produit:
    nom: str
    prix_ht: float
    taux_tva: float = 0.2   # TVA par défaut = 20 %

    def __post_init__(self):
        # Normalisation du nom (supprimer espaces inutiles)
        self.nom = self.nom.strip()

        # Vérifications métier
        if self.prix_ht < 0:
            raise ValueError("Le prix HT doit être positif")

        if not (0 <= self.taux_tva <= 1):
            raise ValueError("Le taux de TVA doit être entre 0 et 1 (ex: 0.2 pour 20%)")

    def prix_ttc(self):
        """Calcule et renvoie le prix TTC."""
        return self.prix_ht * (1 + self.taux_tva)

    def __str__(self):
        """Affichage lisible pour print()."""
        return f"Produit {self.nom} – {self.prix_ht:.2f} € HT – {self.prix_ttc():.2f} € TTC"


# TESTS DANS LE MAIN

if __name__ == "__main__":

    print("\n--- Création de produits valides ---")
    p1 = Produit("Clavier", 50)
    p2 = Produit(" Souris  ", 25.5)   # nom avec espaces
    p3 = Produit("Écran", 150, taux_tva=0.1)   # TVA différente

    print(p1)
    print(p2)  # doit montrer le nom sans espaces
    print(p3)

    print("\n--- Tests d'erreurs ---")

    # Prix invalides
    try:
        Produit("Chaise", -20)
    except ValueError as e:
        print("Erreur capturée (prix invalide) :", e)

    # TVA hors limite
    try:
        Produit("Bureau", 100, taux_tva=1.5)
    except ValueError as e:
        print("Erreur capturée (TVA invalide) :", e)
