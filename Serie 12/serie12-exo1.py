import logging

# Configuration minimale du logging
logging.basicConfig(
    level=logging.INFO,          # Niveau par défaut : INFO
    format="%(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

def traiter_commande(commande):
    logger.debug(f"commande reçue : {commande}")

    if not commande:
        logger.error("commande vide")
        return

    logger.info("vérification du stock...")

    if commande.get("quantite", 0) <= 0:
        logger.error("quantité invalide")
        return

    logger.info(f"commande validée pour le client {commande.get('client')}")
    # autres traitements


if __name__ == "__main__":
    # Test valide
    traiter_commande({"id": 1, "client": "Alice", "quantite": 3})

    # Test commande vide
    traiter_commande({})

    # Test quantité <= 0
    traiter_commande({"id": 2, "client": "Bob", "quantite": 0})
