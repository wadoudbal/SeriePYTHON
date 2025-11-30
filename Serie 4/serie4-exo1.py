# On crée une boucle infinie qui va continuer
# tant que l'utilisateur ne donne pas un âge valide
while True:
    # On demande une saisie
    saisie = input("Entrez votre âge : ")

    try:
        # On essaie de convertir la saisie en entier
        age = int(saisie)

        # Si la conversion réussit, on sort de la boucle
        break

    except ValueError:
        # Si la conversion échoue, on affiche un message
        print("Erreur : vous devez entrer un nombre entier. Réessayez.\n")

# Lorsque la boucle se termine, 'age' contient un entier valide
print(f"Vous avez {age} ans.")
