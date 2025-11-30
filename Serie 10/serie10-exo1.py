# 1) Classe Produit
class Produit:
    def __init__(self, id: int, nom: str, categorie: str, prix: float, stock: int):
        self.id = id
        self.nom = nom
        self.categorie = categorie
        self.prix = prix
        self.stock = stock

    def est_en_rupture(self) -> bool:
        """Renvoie True si le produit est en rupture de stock"""
        return self.stock == 0

    def afficher_resume(self):
        """Affiche un résumé du produit"""
        print(f"[{self.categorie}] {self.nom} - {self.prix:.2f}€ (stock: {self.stock})")


# 2) Classe Catalogue
class Catalogue:
    def __init__(self):
        self.produits = []

    def ajouter_produit(self, produit: Produit):
        self.produits.append(produit)

    def produits_par_categorie(self, categorie: str):
        """Retourne la liste des produits d'une catégorie donnée"""
        return [p for p in self.produits if p.categorie == categorie]

    def prix_moyen(self) -> float:
        """Calcule le prix moyen des produits"""
        if not self.produits:
            return 0
        total = sum(p.prix for p in self.produits)
        return total / len(self.produits)

    def produits_en_rupture(self):
        """Retourne la liste des produits en rupture de stock"""
        return [p for p in self.produits if p.est_en_rupture()]


# 3) Bloc principal
donnees_produits = [
    {"id": 1, "nom": "Clavier",  "categorie": "Informatique", "prix": 39.99, "stock": 10},
    {"id": 2, "nom": "Souris",   "categorie": "Informatique", "prix": 19.99, "stock": 0},
    {"id": 3, "nom": "Écran",    "categorie": "Informatique", "prix": 129.90, "stock": 5},
    {"id": 4, "nom": "Chaise",   "categorie": "Bureau",       "prix": 89.90, "stock": 2}
]

# Créer un catalogue
catalogue = Catalogue()

# Convertir chaque dict en objet Produit et l'ajouter au catalogue
for d in donnees_produits:
    p = Produit(d["id"], d["nom"], d["categorie"], d["prix"], d["stock"])
    catalogue.ajouter_produit(p)

# Afficher le prix moyen
print(f"Prix moyen des produits : {catalogue.prix_moyen():.2f}€\n")

# Afficher les produits en rupture
print("Produits en rupture de stock :")
for p in catalogue.produits_en_rupture():
    p.afficher_resume()
print()

# Afficher les produits de la catégorie "Informatique"
print("Produits de la catégorie Informatique :")
for p in catalogue.produits_par_categorie("Informatique"):
    p.afficher_resume()
