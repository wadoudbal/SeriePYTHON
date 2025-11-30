# On définit la liste fixe de produits
produits = ["PC Portable", "Écran", "Clavier", "Souris", "Casque"]

# On demande à l'utilisateur d'entrer un indice
# L'utilisateur peut entrer n'importe quoi, donc on doit gérer ValueError
saisie = input("Entrez l'indice du produit : ")

try:
    # On essaie de convertir la saisie en entier
    indice = int(saisie)

    # On essaie d'accéder au produit correspondant
    print("Produit sélectionné :", produits[indice])

# Cette exception se déclenche si la saisie ne peut pas être transformée en entier
except ValueError:
    print("Erreur : vous devez entrer un nombre entier.")

# Cette exception se déclenche si l'indice n'existe pas dans la liste
except IndexError:
    print("Indice invalide (doit être entre 0 et", len(produits) - 1, ").")
