class Rectangle:
    def __init__(self, largeur: float, hauteur: float):
        """
        Initialise un rectangle avec une largeur et une hauteur.

        :param largeur: largeur du rectangle
        :param hauteur: hauteur du rectangle
        """
        self.largeur = largeur
        self.hauteur = hauteur

    def surface(self) -> float:
        """Retourne l'aire du rectangle."""
        return self.largeur * self.hauteur

    def perimetre(self) -> float:
        """Retourne le périmètre du rectangle."""
        return 2 * (self.largeur + self.hauteur)

    def afficher(self) -> None:
        """Affiche les informations du rectangle."""
        print(f"Rectangle : {self.largeur} x {self.hauteur}")
        print(f" → Surface : {self.surface()}")
        print(f" → Périmètre : {self.perimetre()}")
        print("-" * 30)


# Bloc principal 
if __name__ == "__main__":
    r1 = Rectangle(4, 5)
    r2 = Rectangle(10, 2)

    r1.afficher()
    r2.afficher()
