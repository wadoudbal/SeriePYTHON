# Liste des notes
notes = [12, 5.5, 17, 9, 13, 8, 10]

# Note minimale
note_min = min(notes)
print("Note minimale :", note_min)

# Note maximale
note_max = max(notes)
print("Note maximale :", note_max)

# Moyenne de la classe
moyenne = sum(notes) / len(notes)
print("Moyenne de la classe :", moyenne)

# Nombre de réussites (notes >= 10)
reussites = sum(1 for n in notes if n >= 10)
print("Nombre de réussites :", reussites)

# Bonus : pourcentage de réussite
pourcentage = (reussites / len(notes)) * 100
print("Pourcentage de réussite :", pourcentage, "%")
