class Employe:
    def __init__(self, nom: str, salaire_base: float):
        self.nom = nom
        self.salaire_base = salaire_base

    def calculer_salaire(self) -> float:
        """Retourne le salaire de base."""
        return self.salaire_base

    def afficher(self):
        """Affiche les informations de l'employé."""
        print(f"Employé : {self.nom} | Salaire : {self.calculer_salaire():.2f} €")


class Developpeur(Employe):
    def __init__(self, nom: str, salaire_base: float, prime_technique: float):
        super().__init__(nom, salaire_base)
        self.prime_technique = prime_technique

    def calculer_salaire(self) -> float:
        """Salaire = base + prime technique."""
        return self.salaire_base + self.prime_technique


class Manager(Employe):
    def __init__(self, nom: str, salaire_base: float, prime_management: float):
        super().__init__(nom, salaire_base)
        self.prime_management = prime_management

    def calculer_salaire(self) -> float:
        """Salaire = base + prime management."""
        return self.salaire_base + self.prime_management


if __name__ == "__main__":
    # --- Création d'employés ---
    e1 = Developpeur("Alice", 2500, 400)
    e2 = Developpeur("Karim", 2800, 600)
    e3 = Manager("Sofia", 3000, 1000)
    e4 = Manager("Jean", 3200, 800)

    # Liste polymorphe
    employes = [e1, e2, e3, e4]

    print("=== Liste des employés ===\n")

    for emp in employes:
        type_employe = emp.__class__.__name__  # nom de la classe (Employe, Developpeur, Manager)
        salaire = emp.calculer_salaire()

        print(f"Type : {type_employe}")
        print(f"Nom : {emp.nom}")
        print(f"Salaire calculé : {salaire:.2f} €")
        print("-" * 40)
