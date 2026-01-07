import json
import logging
from pathlib import Path
from app.predictor import FilierePredictor
from app.models import StudentRequest

# Configurer le logging pour voir les détails
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def verify():
    # 1. Charger les données de test
    test_data_path = Path("test_data.json")
    if not test_data_path.exists():
        print(f"Erreur: {test_data_path} non trouvé.")
        return

    with open(test_data_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    student = StudentRequest(**data)
    print("--- Données de test chargées ---")
    
    # 2. Initialiser le prédicteur
    try:
        predictor = FilierePredictor()
        print("--- Prédicteur initialisé ---")
        
        # 3. Récupérer les infos du modèle
        info = predictor.get_model_info()
        print(f"Modèle: {info.get('type')} avec {info.get('n_features')} features.")
        
        # 4. Faire les prédictions
        print("\n--- Exécution des prédictions ---")
        results = predictor.predict_for_all_filieres(student)
        
        print(f"\nNombre de filières testées: {len(results)}")
        print(f"{'Rang':<5} {'Filière':<30} {'Probabilité':<15} {'Pourcentage':<12}")
        print("-" * 65)
        
        for res in results:
            print(f"{res.rang:<5} {res.filiere:<30} {res.probabilite_reussite:<15.2f} {res.pourcentage:<12.2f}%")
            
        # 5. Conclusion
        if any(res.pourcentage > 0 for res in results):
            print("\nSUCCÈS: Le modèle retourne des prédictions valides.")
        else:
            print("\nALERTE: Toutes les prédictions sont à 0%. Vérifiez le modèle ou les données.")
            
    except Exception as e:
        print(f"\nERREUR lors de la vérification: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    verify()
