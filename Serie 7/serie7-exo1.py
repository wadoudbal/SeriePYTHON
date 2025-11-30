import matplotlib.pyplot as plt

# Données
jours = [1, 2, 3, 4, 5, 6, 7]
trafic = [1200, 1350, 900, 1500, 1700, 1600, 1800]

# Graphique principal
plt.plot(jours, trafic, marker="o")  # Courbe avec marqueurs ronds
plt.title("Trafic du site sur 7 jours")
plt.xlabel("Jour")
plt.ylabel("Nombre de visites")
plt.grid(True)
plt.show()  # Affichage du 1er graphique


#  BONUS : second graphique pour comparer les marqueurs 
plt.plot(jours, trafic, marker="s")  # Courbe avec marqueurs carrés
plt.title("Trafic (comparaison des marqueurs)")
plt.xlabel("Jour")
plt.ylabel("Nombre de visites")
plt.grid(True)
plt.show()  # Second graphique
