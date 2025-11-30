import requests

class JsonPlaceholderClient:
    def __init__(self, base_url="https://jsonplaceholder.typicode.com"):
        self.base_url = base_url

    def _get(self, endpoint):
        """
        Méthode interne pour faire un GET vers un endpoint.
        Retourne les données JSON si succès, sinon None.
        """
        url = self.base_url + endpoint
        try:
            response = requests.get(url, timeout=5)  # timeout de 5 secondes
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Erreur HTTP {response.status_code} pour {url}")
                return None
        except requests.exceptions.RequestException as e:
            print(f"Erreur réseau pour {url} : {e}")
            return None

    def get_posts(self):
        """Retourne la liste de tous les posts"""
        return self._get("/posts") or []

    def get_post(self, post_id):
        """Retourne un post unique par son id"""
        return self._get(f"/posts/{post_id}")

# Bloc principal 
if __name__ == "__main__":
    client = JsonPlaceholderClient()

    # Récupérer tous les posts
    posts = client.get_posts()
    print(f"Nombre total de posts : {len(posts)}")

    # Récupérer le post d'id 1
    post_1 = client.get_post(1)
    if post_1:
        print(f"Post #1 : {post_1['title']}")
        print(f"Contenu : {post_1['body']}")
    else:
        print("Impossible de récupérer le post #1")
