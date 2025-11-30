class CompteBancaire:
    def __init__(self, titulaire: str, solde: float = 0.0):
        """
        Initialise un compte bancaire.

        :param titulaire: nom du propriétaire du compte
        :param solde: solde initial (par défaut 0)
        """
        self.titulaire = titulaire
        self.solde = solde

    def deposer(self, montant: float) -> None:
        """Ajoute un montant positif au solde."""
        if montant <= 0:
            print("[ERREUR] Le montant du dépôt doit être positif.")
            return
        self.solde += montant
        print(f"[DÉPÔT] {montant}€ déposés. Nouveau solde : {self.solde}€")

    def retirer(self, montant: float) -> None:
        """Retire un montant si le solde est suffisant."""
        if montant <= 0:
            print("[ERREUR] Le montant du retrait doit être positif.")
            return

        if montant > self.solde:
            print(f"[ERREUR] Solde insuffisant pour retirer {montant}€. Solde actuel : {self.solde}€")
            return

        self.solde -= montant
        print(f"[RETRAIT] {montant}€ retirés. Nouveau solde : {self.solde}€")

    def afficher(self) -> None:
        """Affiche les informations du compte."""
        print(f"Compte de {self.titulaire} — Solde actuel : {self.solde}€")
        print("-" * 40)


# === Bloc principal ===
if __name__ == "__main__":
    compte = CompteBancaire("Alice")

    compte.afficher()

    compte.deposer(100)
    compte.retirer(30)
    compte.retirer(100)   #  échoue
    compte.deposer(-20)   # affiche une erreur
    compte.retirer(50)

    compte.afficher()
