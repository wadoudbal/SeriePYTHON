# Dictionnaire de départ (cas avec âge)
utilisateur_1 = {
    "nom": "Alice",
    "email": "alice@example.com",
    "age": 30
}

# Dictionnaire sans âge (pour tester)
utilisateur_2 = {
    "nom": "Bob",
    "email": "bob@example.com"
}


# --- 1. Fonction LBYL (Look Before You Leap) ---
def get_age_lbyl(utilisateur):
    """
    Version LBYL : on vérifie la présence de la clé avant de l'utiliser.
    """
    if "age" in utilisateur:              # On vérifie d’abord
        return utilisateur["age"]         # Clé trouvée → OK
    else:
        print("Clé 'age' absente (LBYL).")  # Message d’erreur
        return None                        # Valeur par défaut


# --- 2. Fonction EAFP (Easier to Ask Forgiveness than Permission) ---
def get_age_eafp(utilisateur):
    """
    Version EAFP : on essaye, et si ça casse on gère l’exception.
    """
    try:
        return utilisateur["age"]         # On tente directement
    except KeyError:
        print("Clé 'age' absente (EAFP).")  # Exception → clé manquante
        return None                        # Valeur par défaut


# --- 3. BLOC PRINCIPAL : tests ---
print("=== Test avec utilisateur_1 (avec âge) ===")
print("LBYL :", get_age_lbyl(utilisateur_1))
print("EAFP :", get_age_eafp(utilisateur_1))

print("\n=== Test avec utilisateur_2 (sans âge) ===")
print("LBYL :", get_age_lbyl(utilisateur_2))
print("EAFP :", get_age_eafp(utilisateur_2))
