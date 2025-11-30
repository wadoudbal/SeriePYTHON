def calculer_ca(commandes):
    """Retourne le chiffre d'affaires total sur les commandes payées."""
    total = 0
    for cmd in commandes:
        if cmd["statut"] == "payee":
            total += cmd["montant"]
    return total


def compter_commandes_par_statut(commandes):
    """Retourne un dictionnaire {statut: nombre}."""
    stats = {}
    for cmd in commandes:
        statut = cmd["statut"]
        if statut not in stats:
            stats[statut] = 0
        stats[statut] += 1
    return stats


def totaux_par_client(commandes):
    """Retourne un dictionnaire client → total dépensé."""
    totaux = {}
    for cmd in commandes:
        client = cmd["client"]
        if client not in totaux:
            totaux[client] = 0
        totaux[client] += cmd["montant"]
    return totaux


# LECTURE DU FICHIER

commandes = []

with open("commandes.txt", "r") as fichier:
    for ligne in fichier:
        ligne = ligne.strip()
        if not ligne:
            continue  # ignore les lignes vides

        # découpage
        id_str, client, montant_str, statut = ligne.split(";")

        # dictionnaire représentant une commande
        commande = {
            "id": int(id_str),
            "client": client,
            "montant": float(montant_str),
            "statut": statut
        }

        commandes.append(commande)

# ANALYSE DES COMMANDES

ca = calculer_ca(commandes)
statuts = compter_commandes_par_statut(commandes)
totaux_clients = totaux_par_client(commandes)

# AFFICHAGE

print("Chiffre d’affaires total :", ca, "€")
print("Nombre de commandes par statut :", statuts)
print("Totaux dépensés par client :", totaux_clients)
