# 🐶🐱 Dogs vs Cats — Web App

Application Streamlit qui charge le modèle final du projet (transfer learning
MobileNetV2, format `.keras`) et prédit si une image uploadée est un chien ou un chat.

## Lancer en local

```bash
pip install -r requirements.txt
streamlit run app.py
```

Puis ouvrir http://localhost:8501

> Le fichier `model_cats_dogs.keras` est généré par la section 12 du notebook
> et doit se trouver dans ce dossier.

## Déploiement sur Streamlit Community Cloud

1. Pousser ce dossier dans un repo GitHub.
2. Sur [share.streamlit.io](https://share.streamlit.io) : **New app** → choisir le repo,
   branche `main`, main module `app.py`.
3. ⚠️ **Important** : dans **Advanced settings**, choisir **Python 3.13** (ou 3.12).
   TensorFlow n'a pas encore de wheels pour Python 3.14 (le défaut de la plateforme),
   l'installation échoue sinon. Si l'app existe déjà avec le mauvais Python,
   la supprimer et la redéployer avec le bon réglage.

## Déploiement sur Render (alternative)

1. Créer un repo GitHub contenant le contenu de ce dossier (`app.py`,
   `requirements.txt`, `model_cats_dogs.keras`).
2. Sur [render.com](https://render.com) : **New → Web Service** → connecter le repo.
3. Configuration :
   - **Build command** : `pip install -r requirements.txt`
   - **Start command** : `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`
   - **Environment variable** : `PYTHON_VERSION` = `3.12.6`
4. Déployer, puis récupérer l'URL `https://<votre-app>.onrender.com` et la coller
   dans la section 12 du notebook.

⚠️ Le plan gratuit de Render offre 512 Mo de RAM : TensorFlow y tient juste.
Si le service manque de mémoire, passer à l'instance Starter, ou convertir le
modèle en TensorFlow Lite pour alléger l'inférence.
