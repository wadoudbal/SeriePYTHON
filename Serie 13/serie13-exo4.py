
from dataclasses import dataclass


# VERSION REFACTOREE AVEC @dataclass

@dataclass
class Client:
    nom: str
    email: str
    actif: bool = True   # attribut avec valeur par défaut

    def desactiver(self):
        """Désactive le client en mettant actif à False."""
        self.actif = False


# TESTS DANS LE MAIN

if __name__ == "__main__":
    # Création de plusieurs clients
    c1 = Client("Alice", "alice@example.com")
    c2 = Client("Bob", "bob@example.com", actif=False)
    c3 = Client("Charlie", "charlie@example.com")

    # Affichage direct (dataclass génère automatiquement __repr__)
    print(c1)
    print(c2)
    print(c3)

    # Test de la méthode métier
    c3.desactiver()
    print("Après désactivation :", c3)

# 
# Dataclass = gain de temps + code propre + structure claire.
# ---------------------------------------------------------
# Les dataclasses permettent d'éviter d'écrire à la main :
#  - le constructeur __init__
#  - la méthode __repr__
#  - la comparaison __eq__ (si besoin)
#  - la gestion automatique des attributs
#
# Elles sont très utiles pour les classes qui stockent
# principalement des données ("data containers").
