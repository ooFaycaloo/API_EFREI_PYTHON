# Version Python du projet

Ce projet Python rekodifie le projet Rust fourni : il collecte des données aléatoires via plusieurs APIs (randomuser.me, randommer.io, zenquotes.io, jokeapi.dev) et produit un fichier `user_profile.json`.

Pré-requis
- Python 3.8+
- installer les dépendances : `pip install -r requirements.txt`

Exécution

1. (Optionnel) définir la variable d'environnement `RANDOMMER_API_KEY` si vous avez une clé différente :

```powershell
$env:RANDOMMER_API_KEY = "votre_cle"
```

2. Lancer le script :

```powershell
python main.py
```

Le script génèrera `user_profile.json` dans le répertoire courant.

Notes de sécurité
- Ne pas committer des clés API en clair. Utiliser des variables d'environnement.
