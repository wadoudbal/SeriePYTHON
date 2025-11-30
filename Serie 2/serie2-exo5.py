# Lecture du fichier et création de la liste de notes
notes = []
with open("notes.txt", "r") as fichier:
    for ligne in fichier:
        ligne = ligne.strip()
        if ligne: 
            notes.append(float(ligne)) 

# Calculs
note_min = min(notes)
note_max = max(notes)
moyenne = sum(notes) / len(notes)
reussites = sum(1 for n in notes if n >= 10)
pourcentage = (reussites / len(notes)) * 100

# Affichage
print("Note minimale :", note_min)
print("Note maximale :", note_max)
print("Moyenne :", moyenne)
print("Nombre de notes >= 10 :", reussites)
print("Pourcentage de réussite :", pourcentage, "%")
