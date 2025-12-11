# 1 Dans le fichier score_global.py, la variable globale score est modifiée dans trois endroits :
#   Dans ajouter_bonus() : global score score += 5
#   Dans ajouter_maluss() : global score score -= 3
#   Sans le Scénario de test : print("Score final :", score)

# 2 Explication du code mal conçu
#   ce code est mal conçu car il utilise le mot-clé "global" pour modifier une variable
#   définie en dehors des fonctions. Cela crée des effets de bord : les fonctions ne
#   sont plus indépendantes et modifient l'état global du programme. Cela rend le code
#   difficile à tester, à comprendre et à réutiliser, car le résultat dépend d'une
#   variable extérieure et non des paramètres de la fonction. Une bonne pratique est
#   de rendre les fonctions "pures" : elles reçoivent des valeurs en entrée et renvoient
#   un résultat sans modifier directement la variable globale.

# 3 Réécriture du programme 
def ajouter_bonus(score):
    return score + 5

def ajouter_malus(score):
    return score - 3


#  Scénario de test 
score = 0

score = ajouter_bonus(score)
print("Nouveau score après bonus :", score)

score = ajouter_bonus(score)
print("Nouveau score après bonus :", score)

score = ajouter_malus(score)
print("Nouveau score après malus :", score)

print("Score final :", score)
