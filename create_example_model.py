"""
Script pour créer un modèle d'exemple pour les tests
Ce script crée un modèle factice qui retourne des probabilités aléatoires
UNIQUEMENT À UTILISER POUR LES TESTS - Remplacer par votre vrai modèle
"""
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.datasets import make_classification
import joblib
import numpy as np
import os

# S'assurer que le dossier models existe
os.makedirs('models', exist_ok=True)

# Créer des données d'entraînement factices
# 15 features (comme défini dans config.py)
n_features = 15
X, y = make_classification(
    n_samples=1000,
    n_features=n_features,
    n_informative=10,
    n_redundant=5,
    n_classes=2,
    random_state=42
)

# Créer un pipeline simple
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('classifier', LogisticRegression(random_state=42))
])

# Entraîner le modèle
print("Entraînement du modèle d'exemple...")
pipeline.fit(X, y)

# Sauvegarder le modèle
model_path = 'models/pipeline_model.pkl'
joblib.dump(pipeline, model_path)
print(f"Modèle sauvegardé dans {model_path}")

# Tester le modèle
print("\nTest du modèle:")
test_sample = np.random.rand(1, n_features) * 20  # Simule des notes entre 0 et 20
probas = pipeline.predict_proba(test_sample)
print(f"  Input shape: {test_sample.shape}")
print(f"  Probabilités: {probas}")
print(f"  Classes: {pipeline.classes_}")
print(f"\nModèle prêt à être utilisé!")
print("ATTENTION: Ceci est un modèle d'EXEMPLE. Remplacez-le par votre vrai modèle.")
