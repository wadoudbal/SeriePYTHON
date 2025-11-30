import matplotlib.pyplot as plt

# 1. Données
categories = ["Électronique", "Mode", "Maison", "Sport", "Jeux vidéo"]
ca = [12000, 8000, 6000, 4000, 9000]

# 2. Création du diagramme en barres
plt.bar(categories, ca)

# 3. Titres et labels
plt.title("Chiffre d'affaires par catégorie")
plt.xlabel("Catégorie")
plt.ylabel("CA (€)")

# 4. Bonus : afficher la valeur au-dessus de chaque barre
for i in range(len(categories)):
    plt.text(i, ca[i] + 300, str(ca[i]), ha="center")

# 5. Afficher le graphique
plt.show()
