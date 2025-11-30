import csv
import matplotlib.pyplot as plt

#  1) Chargement des données 
dates = []
trafic = []
revenus = []

with open(r"C:\Users\Abdoul Wadoud\OneDrive\Bureau\Séries\Serie 7\ventes_journalieres.csv", "r", encoding="utf-8") as f:
    lecteur = csv.reader(f)
    next(lecteur) 

    for ligne in lecteur:
        dates.append(ligne[0])          # date
        trafic.append(int(ligne[1]))    # trafic
        revenus.append(float(ligne[3])) # revenu

# 2) Création de la figure avec 2 subplots 
plt.figure(figsize=(10, 7))

# Graphique 1 : Trafic 
plt.subplot(2, 1, 1)   # 2 lignes, 1 colonne, position 1
plt.plot(dates, trafic, marker="o")
plt.title("Trafic quotidien")
plt.ylabel("Visites")
plt.xticks(rotation=45)

# Graphique 2 : Revenu 
plt.subplot(2, 1, 2)   # 2 lignes, 1 colonne, position 2
plt.plot(dates, revenus, marker="o")
plt.title("Revenu quotidien")
plt.xlabel("Date")
plt.ylabel("Revenu (€)")
plt.xticks(rotation=45)

# Améliorer l'espacement
plt.tight_layout()

# Affichage
plt.show()
