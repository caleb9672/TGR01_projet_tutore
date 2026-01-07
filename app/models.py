"""
Modèles Pydantic pour la validation des données d'entrée et de sortie
"""
from pydantic import BaseModel, Field, field_validator
from typing import List


class GradesSeconde(BaseModel):
    """Notes de Seconde"""
    FRS: float = Field(..., ge=0, le=20, description="Français")
    ANG: float = Field(..., ge=0, le=20, description="Anglais")
    MAT: float = Field(..., ge=0, le=20, description="Mathématiques")
    PC: float = Field(..., ge=0, le=20, description="Physique-Chimie")
    SVT: float = Field(..., ge=0, le=20, description="Sciences de la Vie et de la Terre")
    HG: float = Field(..., ge=0, le=20, description="Histoire-Géographie")


class GradesPremiere(BaseModel):
    """Notes de Première"""
    FRS: float = Field(..., ge=0, le=20, description="Français")
    ANG: float = Field(..., ge=0, le=20, description="Anglais")
    MAT: float = Field(..., ge=0, le=20, description="Mathématiques")
    PC: float = Field(..., ge=0, le=20, description="Physique-Chimie")
    SVT: float = Field(..., ge=0, le=20, description="Sciences de la Vie et de la Terre")
    HG: float = Field(..., ge=0, le=20, description="Histoire-Géographie")


class GradesTerminale(BaseModel):
    """Notes de Terminale"""
    FRS: float = Field(..., ge=0, le=20, description="Français")
    ANG: float = Field(..., ge=0, le=20, description="Anglais")
    MAT: float = Field(..., ge=0, le=20, description="Mathématiques")
    PC: float = Field(..., ge=0, le=20, description="Physique-Chimie")
    SVT: float = Field(..., ge=0, le=20, description="Sciences de la Vie et de la Terre")
    HG: float = Field(..., ge=0, le=20, description="Histoire-Géographie")


class StudentRequest(BaseModel):
    """Requête contenant toutes les notes d'un étudiant"""
    seconde: GradesSeconde
    premiere: GradesPremiere
    terminale: GradesTerminale

    class Config:
        json_schema_extra = {
            "example": {
                "seconde": {
                    "FRS": 15.0,
                    "ANG": 14.5,
                    "MAT": 16.0,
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
        }


class FilierePrediction(BaseModel):
    """Prédiction pour une filière"""
    filiere: str = Field(..., description="Nom de la filière")
    probabilite_reussite: float = Field(..., ge=0, le=1, description="Probabilité de réussite (0-1)")
    pourcentage: float = Field(..., ge=0, le=100, description="Pourcentage de réussite (0-100)")
    rang: int = Field(..., ge=1, description="Rang de la filière (1 = meilleure)")


class PredictionResponse(BaseModel):
    """Réponse complète avec toutes les prédictions"""
    predictions: List[FilierePrediction]
    meilleure_filiere: str = Field(..., description="Filière avec la probabilité la plus élevée")
    
    class Config:
        json_schema_extra = {
            "example": {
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
        }


class HealthResponse(BaseModel):
    """Réponse du health check"""
    status: str
    model_loaded: bool
    n_features: int
    n_filieres: int

    model_config = {
        "protected_namespaces": ()
    }
