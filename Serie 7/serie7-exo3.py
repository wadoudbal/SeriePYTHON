import matplotlib.pyplot as plt

# 1. Données sur 10 jours
trafic = [900, 1100, 1300, 1500, 1700, 1900, 2100, 2300, 2500, 2700]
revenu = [2200, 2600, 3000, 3400, 3800, 4200, 4600, 5000, 5400, 5800]

# 2. Nuage de points (avec bonus alpha=0.7)
plt.scatter(trafic, revenu, alpha=0.7)

# 3. Titres et labels
plt.title("Relation entre trafic et revenu")
plt.xlabel("Trafic (visites)")
plt.ylabel("Revenu (€)")

# 4. Grille pour lire plus facilement
plt.grid(True)

# 5. Affichage
plt.show()
