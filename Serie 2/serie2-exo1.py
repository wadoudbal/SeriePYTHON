# Demande du mot de passe
mot_de_passe = input("Entrez votre mot de passe : ")

# Vérification des contraintes
longueur_ok = len(mot_de_passe) >= 8
a_minuscule = any(c.islower() for c in mot_de_passe)
a_majuscule = any(c.isupper() for c in mot_de_passe)
a_chiffre = any(c.isdigit() for c in mot_de_passe)

# Affichage des résultats
if longueur_ok and a_minuscule and a_majuscule and a_chiffre:
    print("Mot de passe valide")
else:
    print("Mot de passe invalide pour les raisons suivantes :")
    if not longueur_ok:
        print("- longueur minimale de 8 caractères")
    if not a_minuscule:
        print("- il manque une lettre minuscule")
    if not a_majuscule:
        print("- il manque une lettre majuscule")
    if not a_chiffre:
        print("- il manque un chiffre")
