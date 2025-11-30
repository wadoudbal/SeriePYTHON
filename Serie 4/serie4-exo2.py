# Fonction de division sécurisée
def division_securisee():
    try:
        numerateur = int(input("Entrez le numérateur : "))
        denominateur = int(input("Entrez le dénominateur : "))

        resultat = numerateur / denominateur

        return resultat

    # Gestion de la saisie non entière
    except ValueError:
        print("Erreur : vous devez entrer des entiers uniquement.")
        return None  # On renvoie None pour signaler l'échec

    # Gestion du cas où on divise par zéro
    except ZeroDivisionError:
        print("Erreur : le dénominateur ne peut pas être zéro.")
        return None

# Bloc principal
if __name__ == "__main__":

    # On appelle la fonction
    res = division_securisee()

    # Selon ce qu'elle renvoie, on affiche un bon message
    if res is None:
        print("La division a échoué.")
    else:
        print(f"Résultat : {res}")
