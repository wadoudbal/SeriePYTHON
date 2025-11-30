import json

#  Fonctions de l'exercice 4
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


 
#   PROGRAMME PRINCIPAL

if __name__ == "__main__":
    with open("commandes.json", "r") as f:
        commandes = json.load(f)

    ca = calculer_ca(commandes)
    stats = compter_commandes_par_statut(commandes)
    totaux = totaux_par_client(commandes)

    top_clients = sorted(totaux.items(), key=lambda x: x[1], reverse=True)

    print("=== Tableau de bord commandes ===")
    print(f"Chiffre d'affaires (commandes payées) : {ca:.2f} €\n")

    print("Nombre de commandes par statut :")
    print(f"  - payee     : {stats.get('payee', 0)}")
    print(f"  - annulee   : {stats.get('annulee', 0)}")
    print(f"  - en_attente: {stats.get('en_attente', 0)}\n")

    print("Top clients :")
    for client, montant in top_clients:
        print(f"  - {client:<20} : {montant:.2f} €")
