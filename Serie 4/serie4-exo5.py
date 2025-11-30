# --- 1. Création d'une exception personnalisée ---
# On crée une nouvelle classe d’exception pour représenter
# un problème spécifique aux commandes e-commerce.
class CommandeInvalideError(Exception):
    pass  # Rien de spécial ici, on hérite simplement de Exception


# --- 2. Fonction de validation d'une commande ---
def valider_commande(montant):
    # Si le montant est <= 0, on considère que c'est illogique
    if montant <= 0:
        raise CommandeInvalideError("Le montant doit être strictement positif.")

    # Si le montant dépasse 10 000€, c'est considéré comme suspect
    if montant > 10_000:
        raise CommandeInvalideError("Montant trop élevé : commande suspecte.")

    # Si aucun problème, la commande est valide
    return True


# --- 3. BLOC PRINCIPAL ---
try:
    # On demande le montant à l’utilisateur
    valeur = float(input("Entrez le montant de la commande : "))

    # On tente de valider la commande
    if valider_commande(valeur):
        print("Commande valide ")

# Saisie non numérique (ex: lettres, symboles…)
except ValueError:
    print("Erreur : veuillez entrer un nombre valide.")

# Gestion des erreurs liées à la logique métier de commande
except CommandeInvalideError as e:
    print("Commande invalide  :", e)
