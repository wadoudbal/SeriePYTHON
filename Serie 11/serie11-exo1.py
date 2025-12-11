# 1
#   Le score global ne sera pas mis à jour.
#    La fonction essaie de modifier la variable score, mais sans global, Python considère que score est une variable locale à l'intérieur de la fonction.
#   Le code ne va donc pas fonctionner.
#    Il affichera ainsi le message d'erreur suivant : UnboundLocalError

# 2 Execution du code 
#    Erreur affichée : UnboundLocalError: cannot access local variable 'score' 
#          where it is not associated with a value
score = 0

def ajouter_points(points):
    print("Score avant :", score)
    score = score + points
    print("Score après :", score)

ajouter_points(10)

# 3 Expliction
#   Dans la fonction score = score + points comme il y a une affectation à score (on lui donne une nouvelle valeur), Python considère automatiquement que :
#        toute variable à laquelle on assigne dans une fonction est locale,
#           même si une variable globale du même nom existe.

# 4 Version corrigée sans global  

def ajouter_points(score_actuel, points):
    nouveau_score = score_actuel + points
    return nouveau_score


#    Programme principal
score = 0
print("Score avant :", score)

score = ajouter_points(score, 10)

print("Score après :", score)
