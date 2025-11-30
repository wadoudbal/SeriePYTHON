# On définit une fonction qui tente de lire un fichier en sécurité
def lire_fichier_securise(nom_fichier):
    try:
        # On essaie d'ouvrir le fichier avec 'with' pour garantir la fermeture automatique
        with open("nom_fichier", "r", encoding="utf-8") as f:
            contenu = f.read()  # On lit tout le contenu du fichier
            return contenu      # Si tout va bien, on renvoie la chaîne du fichier

    # Si le fichier n'existe pas, on capture l'erreur
    except FileNotFoundError:
        print("Erreur : le fichier", nom_fichier, "est introuvable.")
        return None  # On renvoie None pour signaler un problème


# ---------- BLOC PRINCIPAL ----------
# On demande à l'utilisateur le nom du fichier à lire
nom = input("Entrez le nom du fichier à lire : ")

# On appelle la fonction sécurisée
resultat = lire_fichier_securise(nom)

# Si le résultat n'est pas None : la lecture a réussi
if resultat is not None:
    print("\n--- Contenu du fichier ---")
    print(resultat)

# Sinon : la lecture a échoué
else:
    print("Lecture impossible.")
