import os


# --- 1. Fonction LBYL (Look Before You Leap) ---
def lire_fichier_lbyl(nom_fichier):
    """
    Version LBYL : on vérifie d’abord si le fichier existe.
    Retourne le contenu si ok, sinon None.
    """
    if os.path.exists(nom_fichier):  # On vérifie avant de tenter
        with open(nom_fichier, "r", encoding="utf-8") as f:
            return f.read()
    else:
        print(f"[LBYL] Le fichier '{nom_fichier}' n'existe pas.")
        return None


# --- 2. Fonction EAFP (Easier to Ask Forgiveness than Permission) ---
def lire_fichier_eafp(nom_fichier):
    """
    Version EAFP : on tente d’ouvrir le fichier, et on gère l’exception.
    Retourne le contenu si ok, sinon None.
    """
    try:
        with open(nom_fichier, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"[EAFP] Le fichier '{nom_fichier}' est introuvable.")
        return None


# --- 3. BLOC PRINCIPAL : tests ---
if __name__ == "__main__":

    fichier_ok = "exemple.txt"

    # Fichier inexistant pour le test
    fichier_ko = "fichier_qui_n_existe_pas.txt"

    print("=== Test LBYL ===")
    print("Fichier existant :")
    print(lire_fichier_lbyl(fichier_ok))
    print("\nFichier inexistant :")
    print(lire_fichier_lbyl(fichier_ko))

    print("\n\n=== Test EAFP ===")
    print("Fichier existant :")
    print(lire_fichier_eafp(fichier_ok))
    print("\nFichier inexistant :")
    print(lire_fichier_eafp(fichier_ko))
