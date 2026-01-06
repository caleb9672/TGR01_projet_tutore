# API de Prédiction de Filières Universitaires

API FastAPI pour prédire les filières universitaires appropriées pour les étudiants en fonction de leurs notes de lycée.

## 🎯 Fonctionnalités

- Prédiction de filières basée sur un modèle de machine learning
- Probabilités de réussite pour chaque filière
- Classement des filières par ordre de recommandation
- API REST complète avec documentation automatique
- Validation des données d'entrée

## 📋 Prérequis

- Python 3.8+
- pip

## 🚀 Installation

1. **Cloner le projet** (si nécessaire)

2. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

3. **Placer le modèle**

Placez votre fichier modèle `.pkl` dans le dossier `models/`:
```bash
mkdir -p models
# Copier votre fichier pipeline_model.pkl dans models/
```

## ▶️ Démarrage

### Démarrer le serveur

```bash
uvicorn app.main:app --reload
```

Le serveur sera accessible sur `http://localhost:8000`

### Documentation interactive

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 📡 Endpoints

### 1. Health Check
```bash
GET /health
```

Vérifie l'état de l'API et du modèle.

**Exemple de réponse:**
```json
{
    "status": "healthy",
    "model_loaded": true,
    "n_features": 15,
    "n_filieres": 10
}
```

### 2. Liste des Filières
```bash
GET /filieres
```

Retourne la liste des filières disponibles.

### 3. Prédiction
```bash
POST /predict
```

Prédit les filières appropriées pour un étudiant.

**Corps de la requête:**
```json
{
    "seconde": {
        "PC": 14.5,
        "SVT": 13.0,
        "HG": 15.0
    },
    "premiere": {
        "FRS": 16.0,
        "ANG": 14.0,
        "MAT": 15.5,
        "PC": 14.0,
        "SVT": 13.5,
        "HG": 15.5
    },
    "terminale": {
        "FRS": 16.5,
        "ANG": 15.0,
        "MAT": 16.0,
        "PC": 15.0,
        "SVT": 14.0,
        "HG": 16.0
    }
}
```

**Exemple de réponse:**
```json
{
    "predictions": [
        {
            "filiere": "Ingenierie & Technologies",
            "probabilite_reussite": 0.85,
            "pourcentage": 85.0,
            "rang": 1
        },
        {
            "filiere": "Sciences fondamentales",
            "probabilite_reussite": 0.78,
            "pourcentage": 78.0,
            "rang": 2
        }
    ],
    "meilleure_filiere": "Ingenierie & Technologies"
}
```

## 🧪 Tests

### Test avec curl

```bash
# Health check
curl http://localhost:8000/health

# Liste des filières
curl http://localhost:8000/filieres

# Prédiction avec fichier de test
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d @test_data.json
```

### Test avec l'endpoint de test intégré

```bash
curl http://localhost:8000/test-prediction
```

## 📊 Données d'Entrée

Les notes doivent être fournies pour trois années:

### Seconde (3 matières)
- PC: Physique-Chimie
- SVT: Sciences de la Vie et de la Terre
- HG: Histoire-Géographie

### Première (6 matières)
- FRS: Français
- ANG: Anglais
- MAT: Mathématiques
- PC: Physique-Chimie
- SVT: Sciences de la Vie et de la Terre
- HG: Histoire-Géographie

### Terminale (6 matières)
- FRS: Français
- ANG: Anglais
- MAT: Mathématiques
- PC: Physique-Chimie
- SVT: Sciences de la Vie et de la Terre
- HG: Histoire-Géographie

**Total: 15 features**

Les notes doivent être entre 0 et 20 (système français).

## 🎓 Filières Prédites

L'API prédit les probabilités pour 10 filières:

1. Droit
2. Sciences humaines & sociales
3. Lettres & Langues
4. Education & Psychologie
5. Ingenierie & Technologies
6. Economie & Gestion
7. Sciences fondamentales
8. Agronomie & Environnement
9. Autres
10. Sante & Biomedical

## 🏗️ Structure du Projet

```
TGR01_projet_tutore/
├── app/
│   ├── __init__.py          # Initialisation du package
│   ├── main.py              # Application FastAPI
│   ├── models.py            # Modèles Pydantic
│   ├── predictor.py         # Logique de prédiction
│   └── config.py            # Configuration
├── models/
│   └── pipeline_model.pkl   # Modèle ML (à fournir)
├── requirements.txt         # Dépendances Python
├── test_data.json          # Données de test
└── README.md               # Documentation
```

## 🔧 Configuration

La configuration se trouve dans `app/config.py`:
- Chemin du modèle
- Liste des filières
- Ordre des features

## 🤖 Fonctionnement du Modèle

Le modèle est un pipeline binaire (classes: [0, 1]) qui prédit la réussite/échec pour une filière donnée.

**Processus de prédiction:**
1. Réception des notes de l'étudiant
2. Conversion en vecteur de 15 features
3. Boucle sur chaque filière:
   - Exécution de `model.predict_proba(X)`
   - Récupération de la probabilité de réussite (classe 1)
4. Tri des filières par probabilité décroissante
5. Retour des résultats avec classement

## 📝 Notes Techniques

- **Framework**: FastAPI
- **Serveur**: Uvicorn
- **Validation**: Pydantic v2
- **ML**: scikit-learn
- **Logging**: Built-in Python logging

## 🔒 CORS

Le CORS est activé pour tous les domaines (`allow_origins=["*"]`). 
En production, restreindre aux domaines autorisés dans `app/main.py`.

## 🐛 Troubleshooting

### Le modèle ne se charge pas
- Vérifiez que le fichier `pipeline_model.pkl` existe dans `models/`
- Vérifiez que le modèle a une méthode `predict_proba`

### Erreur de validation
- Vérifiez que les notes sont entre 0 et 20
- Vérifiez que toutes les matières sont présentes

### Port déjà utilisé
```bash
# Utiliser un autre port
uvicorn app.main:app --reload --port 8001
```

## 📄 License

Ce projet est destiné à un usage éducatif.
