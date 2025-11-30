# Fonction 1 : calculer la moyenne d'une liste de notes
# notes : list[float]
# retourne : float
# -----------------------------------------------------
def calculer_moyenne(notes: list[float]) -> float:
    return sum(notes) / len(notes)


# Fonction 2 : filtrer les notes suffisantes
# notes : list[float]
# seuil : float
# retourne : list[float]
def filtrer_notes_suffisantes(notes: list[float], seuil: float) -> list[float]:
    result: list[float] = []
    for n in notes:
        if n >= seuil:
            result.append(n)
    return result


# Fonction 3 : formater un message personnalisé
# nom : str
# moyenne : float
# retourne : str
def formater_message(nom: str, moyenne: float) -> str:
    return f"Étudiant {nom} : moyenne = {moyenne:.2f}"


# Bloc principal

if __name__ == "__main__":
    # Liste de notes de l'étudiant
    notes = [12.5, 9.0, 15.0, 8.5, 17.0]

    # 1. Calcul de la moyenne
    moyenne = calculer_moyenne(notes)

    # 2. Filtrer les notes >= 10 (notes suffisantes)
    notes_suffisantes = filtrer_notes_suffisantes(notes, 10)

    # 3. Générer un message formaté
    message = formater_message("Wadoud", moyenne)

    # Affichage
    print("Notes :", notes)
    print("Notes suffisantes (>= 10) :", notes_suffisantes)
    print(message)
    