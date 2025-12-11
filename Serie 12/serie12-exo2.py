import logging

# Configuration du logging
logging.basicConfig(
    filename="commande.log",              # Écriture dans un fichier
    level=logging.DEBUG,                  # Niveau minimal
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
)

logger = logging.getLogger("CommandeLogger")

def traiter_commande(commande):
    """
    Simule un traitement simple de commande.
    Les commandes valides sont : 'start', 'stop', 'status'
    """

    commandes_valides = ["start", "stop", "status"]

    logger.info(f"Réception de la commande : {commande}")

    if commande not in commandes_valides:
        logger.error(f"Commande invalide : {commande}")
        return f"Erreur : commande '{commande}' inconnue."

    logger.debug(f"Traitement en cours pour : {commande}")

    if commande == "start":
        return "Système démarré."
    elif commande == "stop":
        return "Système arrêté."
    elif commande == "status":
        return "Système opérationnel."


# Appels pour tester

print(traiter_commande("start"))   # commande valide
print(traiter_commande("danser"))  # commande invalide (génère ERROR)
