# Fonctions

def calculer_ca(commandes):
    """Retourne le chiffre d'affaires total des commandes payées."""
    return sum(c["montant"] for c in commandes if c["statut"] == "payee")


def compter_commandes_par_statut(commandes):
    """Retourne un dictionnaire {statut: nombre de commandes}."""
    statuts = {"payee": 0, "annulee": 0, "en_attente": 0}
    for c in commandes:
        if c["statut"] in statuts:
            statuts[c["statut"]] += 1
    return statuts


def totaux_par_client(commandes):
    """Retourne un dictionnaire {client: total dépensé}."""
    depenses_clients = {}
    for c in commandes:
        client = c["client"]
        montant = c["montant"]
        if client in depenses_clients:
            depenses_clients[client] += montant
        else:
            depenses_clients[client] = montant
    return depenses_clients


# Bloc principal
if __name__ == "__main__":

    commandes = [
        {"id": 1, "client": "alice@example.com",  "montant": 49.90, "statut": "payee"},
        {"id": 2, "client": "bob@example.com",    "montant": 15.00, "statut": "annulee"},
        {"id": 3, "client": "alice@example.com",  "montant": 19.90, "statut": "payee"},
        {"id": 4, "client": "charlie@example.com","montant": 120.0, "statut": "en_attente"},
        {"id": 5, "client": "bob@example.com",    "montant": 35.0,  "statut": "payee"},
    ]

    # Calcul du chiffre d'affaires
    ca = calculer_ca(commandes)
    print("Chiffre d'affaires total (commandes payées) :", ca)

    # Comptage des commandes par statut
    nb_commandes = compter_commandes_par_statut(commandes)
    print("Nombre de commandes par statut :", nb_commandes)

    # Totaux par client
    depenses = totaux_par_client(commandes)
    print("Montant total dépensé par client :", depenses)
