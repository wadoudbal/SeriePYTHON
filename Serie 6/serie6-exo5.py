class Client:
    def __init__(self, nom: str, email: str):
        self.nom = nom
        self.email = email


class LigneCommande:
    def __init__(self, description: str, quantite: int, prix_unitaire: float):
        self.description = description
        self.quantite = quantite
        self.prix_unitaire = prix_unitaire

    def total_ligne(self) -> float:
        """Retourne le total pour cette ligne."""
        return self.quantite * self.prix_unitaire


class Commande:
    def __init__(self, client: Client):
        self.client = client
        self.lignes: list[LigneCommande] = []

    def ajouter_ligne(self, ligne: LigneCommande):
        self.lignes.append(ligne)

    def total(self) -> float:
        return sum(ligne.total_ligne() for ligne in self.lignes)


if __name__ == "__main__":
    # --- Création du client ---
    client = Client("Alice Martin", "alice@example.com")

    # --- Création des lignes de commande ---
    ligne1 = LigneCommande("Pack 10h de support", 1, 299.99)
    ligne2 = LigneCommande("Formation Python (niveau 1)", 2, 149.99)
    ligne3 = LigneCommande("Maintenance serveur mensuelle", 3, 79.99)

    # --- Création de la commande ---
    commande = Commande(client)

    # Ajout des lignes
    commande.ajouter_ligne(ligne1)
    commande.ajouter_ligne(ligne2)
    commande.ajouter_ligne(ligne3)

    # --- Récapitulatif ---
    print("=== RÉCAPITULATIF COMMANDE ===\n")
    print(f"Client : {commande.client.nom}")
    print(f"Email : {commande.client.email}\n")

    print("Lignes de commande :")
    for ligne in commande.lignes:
        print(f"- {ligne.description} x{ligne.quantite} → {ligne.total_ligne():.2f} €")

    print("\nTOTAL COMMANDE :", f"{commande.total():.2f} €")
