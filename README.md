# 🐶🐱 Dogs vs Cats — Web App

Projet final de classification d'images : un notebook qui construit et compare
plusieurs CNN, et une application Streamlit qui charge le modèle final (transfer
learning MobileNetV2, format `.keras`) et prédit si une image uploadée est un chien ou un chat.

## Contenu

| Fichier | Rôle |
|---|---|
| `projet_final_classification_images.ipynb` | Notebook du projet, rempli avec les outputs (sections 1 à 12) |
| `app.py` | Webapp Streamlit |
| `model_cats_dogs.keras` | Modèle définitif, sauvegardé par la section 12 du notebook |
| `render.yaml` | Configuration de déploiement Render |

## Résultats (1000 images de test)

| Modèle | Accuracy |
|---|---|
| CNN from scratch | 74,1 % |
| CNN + data augmentation | 80,1 % |
| Transfer learning MobileNetV2 (modèle retenu) | **98,1 %** |

## Relancer le notebook

Extraire `data_cats_and_dogs.zip` dans un dossier `data/` à la racine du projet
(`data/data_cats_and_dogs/train` et `.../validation`, sous-dossiers `cats` et `dogs`).
Le dossier `data/` est ignoré par git. Dépendances supplémentaires pour le notebook :
`pandas matplotlib seaborn scikit-learn scipy`.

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

## Déploiement sur Render (stack recommandé par les consignes)

Le plus simple : sur [render.com](https://render.com), **New → Blueprint** → connecter
ce repo. Render lit `render.yaml` et configure le service automatiquement.

Ou manuellement :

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
