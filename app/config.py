"""
Configuration centralisée pour l'API de prédiction de filières
"""
import os
from pathlib import Path

# Chemin racine du projet
BASE_DIR = Path(__file__).resolve().parent.parent

# Chemin du modèle (fourni par l'utilisateur dans la racine)
MODEL_PATH = BASE_DIR / "model_pipeline.pkl"

# Liste des filières universitaires
FILIERES = [
    "Droit",
    "Sciences humaines & sociales",
    "Lettres & Langues",
    "Education & Psychologie",
    "Ingenierie & Technologies",
    "Economie & Gestion",
    "Sciences fondamentales",
    "Agronomie & Environnement",
    "Autres",
    "Sante & Biomedical"
]

# Ordre des features (important pour le modèle)
# Total: 19 features (6 Seconde + 6 Première + 6 Terminale + 1 Parcours_aggr)
FEATURE_ORDER = [
    "SEC.FRS.MOY_1_2",
    "SEC.ANG.MOY_1_2",
    "SEC.MAT.MOY_1_2",
    "SEC.PC.MOY_1_2",
    "SEC.SVT.MOY_1_2",
    "SEC.HG.MOY_1_2",
    "PRE.FRS.MOY_1_2",
    "PRE.ANG.MOY_1_2",
    "PRE.MAT.MOY_1_2",
    "PRE.PC.MOY_1_2",
    "PRE.SVT.MOY_1_2",
    "PRE.HG.MOY_1_2",
    "TER.FRS.MOY_1_2",
    "TER.ANG.MOY_1_2",
    "TER.MAT.MOY_1_2",
    "TER.PC.MOY_1_2",
    "TER.SVT.MOY_1_2",
    "TER.HG.MOY_1_2",
    "Parcours_aggr",
    "SEC.LITT",
    "SEC.SCIENCE",
    "PRE.LITT",
    "PRE.SCIENCE",
    "TER.LITT",
    "TER.SCIENCE",
]
