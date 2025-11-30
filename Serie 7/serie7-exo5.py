import csv


dates = []
revenus = []
trafic = []

with open(r"C:\Users\Abdoul Wadoud\OneDrive\Bureau\Séries\Serie 7\ventes_journalieres.csv", "r", encoding="utf-8") as f:

    lecteur = csv.reader(f)
    next(lecteur)  # sauter l'en-tête

    for ligne in lecteur:
        date = ligne[0]
        t = int(ligne[1])
        r = float(ligne[3])

        dates.append(date)
        trafic.append(t)
        revenus.append(r)

import matplotlib.pyplot as plt

plt.plot(dates, revenus, marker="o")

plt.title("Revenu quotidien")
plt.xlabel("Date")
plt.ylabel("Revenu (€)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

import matplotlib.pyplot as plt

fig, ax1 = plt.subplots()

# Axe gauche = revenus
ax1.plot(dates, revenus, marker="o", label="Revenu (€)")
ax1.set_xlabel("Date")
ax1.set_ylabel("Revenu (€)")
ax1.tick_params(axis="x", rotation=45)

# Axe droit = trafic
ax2 = ax1.twinx()
ax2.plot(dates, trafic, marker="s", linestyle="--", label="Trafic", color="orange")
ax2.set_ylabel("Trafic (visites)")

plt.title("Trafic et Revenu quotidien")
plt.tight_layout()
plt.show()
