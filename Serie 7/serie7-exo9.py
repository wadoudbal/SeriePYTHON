import csv
import matplotlib.pyplot as plt

# 1) Lecture des revenus depuis le CSV
dates = []
revenus = []

with open(r"C:\Users\Abdoul Wadoud\OneDrive\Bureau\Séries\Serie 7\ventes_journalieres.csv", "r", encoding="utf-8") as f: 
    lecteur = csv.reader(f)
    next(lecteur)  # sauter l'en-tête
    for ligne in lecteur:
        dates.append(ligne[0])
        revenus.append(float(ligne[3]))  # colonne revenu

# 2) Calcul de la moyenne mobile
def moyenne_mobile(liste_valeurs, fenetre):
    resultat = []
    for i in range(len(liste_valeurs)):
        if i < fenetre - 1:
            resultat.append(None) 
        else:
            bloc = liste_valeurs[i-fenetre+1 : i+1]
            resultat.append(sum(bloc) / fenetre)
    return resultat

revenus_mm3 = moyenne_mobile(revenus, 3)

#  3) Tracé du graphique
plt.figure(figsize=(10, 5))
plt.plot(dates, revenus, marker="o", label="Revenus journaliers")
plt.plot(dates, revenus_mm3, linestyle="--", color="red", label="Moyenne mobile 3 jours")
plt.title("Revenus journaliers et moyenne mobile sur 3 jours")
plt.xlabel("Date")
plt.ylabel("Revenu (€)")
plt.xticks(rotation=45)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
