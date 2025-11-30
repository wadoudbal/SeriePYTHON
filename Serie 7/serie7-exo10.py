import csv
import matplotlib.pyplot as plt

# 1) Lecture des données 
dates = []
trafic = []
nb_commandes = []
revenus = []

with open(r"C:\Users\Abdoul Wadoud\OneDrive\Bureau\Séries\Serie 7\ventes_journalieres.csv", "r", encoding="utf-8") as f: 
    lecteur = csv.reader(f)
    next(lecteur)  # sauter l'en-tête
    for ligne in lecteur:
        dates.append(ligne[0])
        trafic.append(int(ligne[1]))
        nb_commandes.append(int(ligne[2]))
        revenus.append(float(ligne[3]))

# 2) Calcul du CA hebdomadaire pour le subplot 2,2
totaux_semaines = []
taille_semaine = 7
for i in range(0, len(revenus), taille_semaine):
    bloc = revenus[i:i+taille_semaine]
    totaux_semaines.append(sum(bloc))

labels_semaines = [f"S{i+1}" for i in range(len(totaux_semaines))]

# 3) Création de la figure 2x2 
plt.figure(figsize=(12, 8))

# (1,1) Courbe du trafic
plt.subplot(2, 2, 1)
plt.plot(dates, trafic, marker="o")
plt.title("Trafic quotidien")
plt.xticks(rotation=45)
plt.grid(True)

# (1,2) Courbe du revenu
plt.subplot(2, 2, 2)
plt.plot(dates, revenus, marker="o", color="green")
plt.title("Revenu quotidien")
plt.xticks(rotation=45)
plt.grid(True)

# (2,1) Histogramme des revenus
plt.subplot(2, 2, 3)
plt.hist(revenus, bins=7, color="orange", edgecolor="black")
plt.title("Distribution des revenus")
plt.xlabel("Revenu (€)")
plt.ylabel("Fréquence")
plt.grid(axis="y")

# (2,2) Barres du CA hebdomadaire
plt.subplot(2, 2, 4)
plt.bar(labels_semaines, totaux_semaines, color="purple")
plt.title("CA total par semaine")
plt.xlabel("Semaine")
plt.ylabel("Revenu (€)")
plt.grid(axis="y")

# Titre global
plt.suptitle("Tableau de bord e-commerce", fontsize=16)
plt.tight_layout(rect=[0, 0, 1, 0.95])

# Bonus : sauvegarde de la figure
plt.savefig("dashboard.png")
plt.show()
