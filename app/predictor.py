"""
Logique de prédiction pour les filières universitaires
"""
import joblib
import pandas as pd
import numpy as np
from pathlib import Path
from typing import List, Dict, Any
import logging

from .config import MODEL_PATH, FILIERES, FEATURE_ORDER
from .models import StudentRequest, FilierePrediction

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class FilierePredictor:
    """Classe pour charger le modèle et faire des prédictions"""
    
    def __init__(self, model_path: Path = MODEL_PATH):
        """
        Initialise le prédicteur et charge le modèle
        
        Args:
            model_path: Chemin vers le fichier .pkl du modèle
        """
        self.model_path = model_path
        self.model = None
        self.filieres = FILIERES
        self.feature_order = FEATURE_ORDER
        self._load_model()
    
    def _load_model(self):
        """Charge le modèle depuis le fichier .pkl"""
        try:
            if not self.model_path.exists():
                logger.error(f"Le fichier modèle n'existe pas: {self.model_path}")
                raise FileNotFoundError(f"Modèle non trouvé: {self.model_path}")
            
            self.model = joblib.load(self.model_path)
            logger.info(f"Modèle chargé avec succès depuis {self.model_path}")
            
            # Vérifier le type du modèle
            if hasattr(self.model, 'predict_proba'):
                logger.info(f"Type de modèle: {type(self.model).__name__}")
            else:
                raise ValueError("Le modèle doit avoir une méthode predict_proba")
                
        except Exception as e:
            logger.error(f"Erreur lors du chargement du modèle: {e}")
            raise
    
    def prepare_base_features(self, student: StudentRequest) -> Dict[str, float]:
        """
        Prépare un dictionnaire des notes de l'étudiant
        
        Args:
            student: Objet StudentRequest contenant les notes
            
        Returns:
            Dictionnaire avec les noms de features et leurs valeurs
        """
        features_dict = {}
        
        # Notes de Seconde
        features_dict["SEC.FRS.MOY_1_2"] = student.seconde.FRS
        features_dict["SEC.ANG.MOY_1_2"] = student.seconde.ANG
        features_dict["SEC.MAT.MOY_1_2"] = student.seconde.MAT
        features_dict["SEC.PC.MOY_1_2"] = student.seconde.PC
        features_dict["SEC.SVT.MOY_1_2"] = student.seconde.SVT
        features_dict["SEC.HG.MOY_1_2"] = student.seconde.HG
        
        # Agrégats Seconde
        features_dict["SEC.LITT"] = (student.seconde.FRS + student.seconde.ANG + student.seconde.HG) / 3.0
        features_dict["SEC.SCIENCE"] = (student.seconde.MAT + student.seconde.PC + student.seconde.SVT) / 3.0
        
        # Notes de Première
        features_dict["PRE.FRS.MOY_1_2"] = student.premiere.FRS
        features_dict["PRE.ANG.MOY_1_2"] = student.premiere.ANG
        features_dict["PRE.MAT.MOY_1_2"] = student.premiere.MAT
        features_dict["PRE.PC.MOY_1_2"] = student.premiere.PC
        features_dict["PRE.SVT.MOY_1_2"] = student.premiere.SVT
        features_dict["PRE.HG.MOY_1_2"] = student.premiere.HG
        
        # Agrégats Première
        features_dict["PRE.LITT"] = (student.premiere.FRS + student.premiere.ANG + student.premiere.HG) / 3.0
        features_dict["PRE.SCIENCE"] = (student.premiere.MAT + student.premiere.PC + student.premiere.SVT) / 3.0
        
        # Notes de Terminale
        features_dict["TER.FRS.MOY_1_2"] = student.terminale.FRS
        features_dict["TER.ANG.MOY_1_2"] = student.terminale.ANG
        features_dict["TER.MAT.MOY_1_2"] = student.terminale.MAT
        features_dict["TER.PC.MOY_1_2"] = student.terminale.PC
        features_dict["TER.SVT.MOY_1_2"] = student.terminale.SVT
        features_dict["TER.HG.MOY_1_2"] = student.terminale.HG
        
        # Agrégats Terminale
        features_dict["TER.LITT"] = (student.terminale.FRS + student.terminale.ANG + student.terminale.HG) / 3.0
        features_dict["TER.SCIENCE"] = (student.terminale.MAT + student.terminale.PC + student.terminale.SVT) / 3.0
        
        return features_dict
    
    def predict_for_all_filieres(self, student: StudentRequest) -> List[FilierePrediction]:
        """
        Prédit la probabilité de réussite pour toutes les filières
        
        Le modèle attend 19 colonnes dont 'Parcours_aggr' qui est le nom de la filière.
        On boucle sur chaque filière, on l'injecte dans le vecteur et on prédit.
        
        Args:
            student: Objet StudentRequest avec les notes de l'étudiant
            
        Returns:
            Liste de FilierePrediction triée par probabilité décroissante
        """
        if self.model is None:
            raise RuntimeError("Le modèle n'est pas chargé")
        
        # Préparer les notes de base
        base_features = self.prepare_base_features(student)
        
        predictions = []
        
        # Boucler sur chaque filière
        for filiere in self.filieres:
            try:
                # Créer une copie des features et ajouter la filière
                current_features = base_features.copy()
                current_features["Parcours_aggr"] = filiere
                
                # Créer un DataFrame avec une seule ligne
                X_df = pd.DataFrame([current_features])[self.feature_order]
                
                # Faire la prédiction de probabilité (une seule fois pour l'efficacité)
                proba = self.model.predict_proba(X_df)
                prob_raw = float(proba[0][1])
                
                # Décision binaire (0 ou 1) basée sur le seuil de 0.5
                decision = 1.0 if prob_raw >= 0.5 else 0.0
                
                predictions.append({
                    "filiere": filiere,
                    "probabilite_reussite": decision,
                    "pourcentage": prob_raw * 100,
                })
                
            except Exception as e:
                logger.error(f"Erreur lors de la prédiction pour '{filiere}': {e}")
                predictions.append({
                    "filiere": filiere,
                    "probabilite_reussite": 0.0,
                    "pourcentage": 0.0,
                })
        
        # Trier par probabilité décroissante
        predictions.sort(key=lambda x: x["probabilite_reussite"], reverse=True)
        
        # Ajouter le rang
        result = []
        for i, pred in enumerate(predictions, start=1):
            result.append(FilierePrediction(
                filiere=pred["filiere"],
                probabilite_reussite=pred["probabilite_reussite"],
                pourcentage=pred["pourcentage"],
                rang=i
            ))
        
        return result
    
    def get_model_info(self) -> Dict:
        """Retourne des informations sur le modèle chargé"""
        if self.model is None:
            return {"loaded": False}
        
        info = {
            "loaded": True,
            "type": type(self.model).__name__,
            "n_features": len(self.feature_order),
        }
        
        # Essayer de récupérer les classes si disponible
        if hasattr(self.model, 'classes_'):
            info["classes"] = self.model.classes_.tolist()
        
        return info
