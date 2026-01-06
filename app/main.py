"""
API FastAPI pour la prédiction de filières universitaires
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import logging
from typing import List
import os

from .models import StudentRequest, PredictionResponse, HealthResponse, FilierePrediction
from .predictor import FilierePredictor
from .config import FILIERES

# Configuration du logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Créer l'application FastAPI
app = FastAPI(
    title="API Prédiction de Filières Universitaires",
    description="API pour prédire les filières universitaires adaptées aux étudiants en fonction de leurs notes",
    version="1.0.0"
)

# Servir les fichiers statiques
# Assurez-vous que le dossier 'static' existe à la racine du projet
static_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static")
app.mount("/static", StaticFiles(directory=static_path), name="static")

@app.get("/", tags=["UI"])
async def read_index():
    """Sert la page d'accueil de l'interface utilisateur"""
    return FileResponse(os.path.join(static_path, "index.html"))

# Ajouter CORS pour permettre les requêtes depuis différents domaines
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En production, spécifier les origines autorisées
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialiser le prédicteur (charger le modèle au démarrage)
predictor = None

@app.on_event("startup")
async def startup_event():
    """Charger le modèle au démarrage de l'application"""
    global predictor
    try:
        logger.info("Chargement du modèle...")
        predictor = FilierePredictor()
        logger.info("Modèle chargé avec succès!")
    except Exception as e:
        logger.error(f"Erreur lors du chargement du modèle: {e}")
        logger.warning("L'API démarre sans modèle chargé. Les prédictions échoueront.")


@app.get("/", tags=["Info"])
async def root():
    """Page d'accueil de l'API"""
    return {
        "message": "API de Prédiction de Filières Universitaires",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health"
    }


@app.get("/health", response_model=HealthResponse, tags=["Info"])
async def health_check():
    """
    Vérifier l'état de l'API et du modèle
    
    Returns:
        Statut de l'API et informations sur le modèle
    """
    if predictor is None:
        return HealthResponse(
            status="unhealthy",
            model_loaded=False,
            n_features=0,
            n_filieres=len(FILIERES)
        )
    
    model_info = predictor.get_model_info()
    
    return HealthResponse(
        status="healthy" if model_info["loaded"] else "unhealthy",
        model_loaded=model_info["loaded"],
        n_features=model_info.get("n_features", 0),
        n_filieres=len(FILIERES)
    )


@app.get("/filieres", response_model=List[str], tags=["Info"])
async def get_filieres():
    """
    Récupérer la liste des filières disponibles
    
    Returns:
        Liste des noms de filières
    """
    return FILIERES


@app.post("/predict", response_model=PredictionResponse, tags=["Prédiction"])
async def predict_filiere(student: StudentRequest):
    """
    Prédire les filières appropriées pour un étudiant
    
    Args:
        student: Notes de l'étudiant (Seconde, Première, Terminale)
        
    Returns:
        Prédictions pour toutes les filières avec probabilités et classement
        
    Raises:
        HTTPException: Si le modèle n'est pas chargé ou si une erreur survient
    """
    if predictor is None:
        raise HTTPException(
            status_code=503,
            detail="Le modèle n'est pas disponible. Vérifiez que le fichier .pkl existe."
        )
    
    try:
        # Faire les prédictions pour toutes les filières
        logger.info("Traitement de la requête de prédiction...")
        predictions = predictor.predict_for_all_filieres(student)
        
        # La meilleure filière est celle avec le rang 1
        meilleure_filiere = predictions[0].filiere
        
        return PredictionResponse(
            predictions=predictions,
            meilleure_filiere=meilleure_filiere
        )
        
    except Exception as e:
        logger.error(f"Erreur lors de la prédiction: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Erreur lors de la prédiction: {str(e)}"
        )


@app.get("/test-prediction", tags=["Dev"])
async def test_prediction():
    """
    Endpoint de test avec des données d'exemple
    
    Utile pour tester rapidement l'API sans envoyer de données
    """
    # Données d'exemple
    test_student = StudentRequest(
        seconde={
            "FRS": 16.0,
            "ANG": 14.0,
            "MAT": 15.5,
            "PC": 14.0,
            "SVT": 13.5,
            "HG": 15.5
        },
        premiere={
            "FRS": 16.0,
            "ANG": 14.0,
            "MAT": 15.5,
            "PC": 14.0,
            "SVT": 13.5,
            "HG": 15.5
        },
        terminale={
            "FRS": 16.5,
            "ANG": 15.0,
            "MAT": 16.0,
            "PC": 15.0,
            "SVT": 14.0,
            "HG": 16.0
        }
    )
    
    return await predict_filiere(test_student)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
