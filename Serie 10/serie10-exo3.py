import requests

def recuperer_posts():
    url = "https://jsonplaceholder.typicode.com/posts"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Erreur HTTP : {response.status_code}")
            return []
    except requests.exceptions.RequestException as e:
        print(f"Erreur réseau : {e}")
        return []

#  Récupération des posts 
posts = recuperer_posts() 

# Analyse
stats_par_user = {}

for post in posts:
    user_id = post["userId"]
    titre = post["title"]

    if user_id not in stats_par_user:
        stats_par_user[user_id] = {"nb_posts": 0, "somme_longueurs_titres": 0}

    stats_par_user[user_id]["nb_posts"] += 1
    stats_par_user[user_id]["somme_longueurs_titres"] += len(titre)

# Calcul de la moyenne des titres
for user_id, stats in stats_par_user.items():
    nb = stats["nb_posts"]
    stats["longueur_moyenne_titre"] = stats["somme_longueurs_titres"] / nb
    del stats["somme_longueurs_titres"]

# Tri par nombre de posts décroissant
users_tries = sorted(stats_par_user.items(), key=lambda x: x[1]["nb_posts"], reverse=True)

# Afficher le top 3
for user_id, stats in users_tries[:3]:
    print(
        f"User {user_id} : {stats['nb_posts']} posts "
        f"(longueur moyenne titre : {stats['longueur_moyenne_titre']:.1f})"
    )
