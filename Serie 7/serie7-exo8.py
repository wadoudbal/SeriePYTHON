import csv
import matplotlib.pyplot as plt

# 1) Lecture des revenus depuis le CSV 
revenus = []

with open(r"C:\Users\Abdoul Wadoud\OneDrive\Bureau\Séries\Serie 7\ventes_journalieres.csv", "r", encoding="utf-8") as f:
    lecteur = csv.reader(f)
    next(lecteur)  # sauter l'en-tête
    for ligne in lecteur:
        revenus.append(float(ligne[3]))  # colonne revenu

# 2) Boxplot simple
plt.figure(figsize=(6, 5))
plt.boxplot(revenus)
plt.title("Distribution des revenus journaliers")
plt.ylabel("Revenu (€)")
plt.show()


# 3) Bonus : boxplots comparatifs par périodes (semaines 1-2 vs semaines 3-4) 
# On suppose au moins 28 jours dans le CSV
revenus_s1_s2 = revenus[:14]  # semaines 1 et 2
revenus_s3_s4 = revenus[14:28]  # semaines 3 et 4

plt.figure(figsize=(8, 5))
plt.boxplot([revenus_s1_s2, revenus_s3_s4], labels=["S1-S2", "S3-S4"])
plt.title("Comparaison des revenus : sem. 1-2 vs sem. 3-4")
plt.ylabel("Revenu (€)")
plt.show()
