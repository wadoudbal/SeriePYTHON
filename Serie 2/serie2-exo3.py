# Données
commandes = [
    {"id": 1, "client": "alice@example.com",  "montant": 49.90, "statut": "payee"},
    {"id": 2, "client": "bob@example.com",    "montant": 15.00, "statut": "annulee"},
    {"id": 3, "client": "alice@example.com",  "montant": 19.90, "statut": "payee"},
    {"id": 4, "client": "charlie@example.com","montant": 120.0, "statut": "en_attente"},
    {"id": 5, "client": "bob@example.com",    "montant": 35.0,  "statut": "payee"},
]

# Chiffre d'affaires total (commandes payées)
chiffre_affaires = sum(c["montant"] for c in commandes if c["statut"] == "payee")
print("Chiffre d'affaires total :", chiffre_affaires)

# Nombre de commandes par statut
statuts = {"payee": 0, "annulee": 0, "en_attente": 0}
for c in commandes:
    if c["statut"] in statuts:
        statuts[c["statut"]] += 1
print("Nombre de commandes par statut :", statuts)

# Montant total dépensé par chaque client
depenses_clients = {}
for c in commandes:
    client = c["client"]
    montant = c["montant"]
    if client in depenses_clients:
        depenses_clients[client] += montant
    else:
        depenses_clients[client] = montant
print("Montant total dépensé par client :", depenses_clients)
