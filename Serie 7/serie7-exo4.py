import matplotlib.pyplot as plt

# 1. Liste de revenus sur 25 jours
revenus = [
    2000, 2200, 2500, 2600, 2700, 2800, 3000, 3100, 3200, 3500,
    3600, 3800, 4000, 4200, 4500, 4700, 4800, 5000, 5200, 5400,
    5600, 5800, 6000, 6200, 6500
]

# 2. Histogramme
plt.hist(revenus, bins=7)

# 3. Titres et labels
plt.title("Distribution des revenus journaliers")
plt.xlabel("Revenu (€)")
plt.ylabel("Fréquence")

# 4. Affichage
plt.show()
