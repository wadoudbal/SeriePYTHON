import csv
import matplotlib.pyplot as plt

# 1) Lecture du fichier
dates = []
revenus = []

with open(r"C:\Users\Abdoul Wadoud\OneDrive\Bureau\Séries\Serie 7\ventes_journalieres.csv", "r", encoding="utf-8") as f:
    lecteur = csv.reader(f)
    next(lecteur)  # sauter l'en-tête

    for ligne in lecteur:
        dates.append(ligne[0])
        revenus.append(float(ligne[3]))


# 2) Regrouper par semaines
taille_semaine = 7
totaux_semaines = []

for i in range(0, len(revenus), taille_semaine):
    bloc = revenus[i:i+taille_semaine]
    totaux_semaines.append(sum(bloc))

# Création des labels : S1, S2, S3, 
labels = [f"S{i+1}" for i in range(len(totaux_semaines))]


# 3) Tracer le diagramme en barres 
plt.figure(figsize=(8, 5))
plt.bar(labels, totaux_semaines)

plt.title("Chiffre d'affaires total par semaine")
plt.xlabel("Semaine")
plt.ylabel("Revenu total (€)")

plt.tight_layout()
plt.show()
