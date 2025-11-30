import json

# Liste de commandes (exercice précédent) 
commandes = [
    {"id": 1, "client": "alice@example.com",  "montant": 49.90, "statut": "payee"},
    {"id": 2, "client": "bob@example.com",    "montant": 15.00, "statut": "annulee"},
    {"id": 3, "client": "alice@example.com",  "montant": 19.90, "statut": "payee"},
    {"id": 4, "client": "charlie@example.com","montant": 120.0, "statut": "en_attente"},
    {"id": 5, "client": "bob@example.com",    "montant": 35.0,  "statut": "payee"},
]

# Conversion en JSON 
json_str = json.dumps(commandes, indent=2)

# Affichage
print("JSON généré :")
print(json_str)

# Écriture dans un fichier 
with open("commandes.json", "w") as f:
    f.write(json_str)

print("\nFichier commandes.json créé ✔️")

import json

# Fonctions de l'exercice 4 
def calculer_ca(commandes):
    total = 0
    for cmd in commandes:
        if cmd["statut"] == "payee":
            total += cmd["montant"]
    return total

def compter_commandes_par_statut(commandes):
    stats = {}
    for cmd in commandes:
        statut = cmd["statut"]
        stats[statut] = stats.get(statut, 0) + 1
    return stats

def totaux_par_client(commandes):
    totaux = {}
    for cmd in commandes:
        client = cmd["client"]
        totaux[client] = totaux.get(client, 0) + cmd["montant"]
    return totaux


# Lecture du JSON
with open("commandes.json", "r") as f:
    commandes = json.load(f)

# Analyse 
ca = calculer_ca(commandes)
stats = compter_commandes_par_statut(commandes)
totaux = totaux_par_client(commandes)

# Affichage 
print("Chiffre d'affaires :", ca, "€")
print("Commandes par statut :", stats)
print("Totaux par client :", totaux)
