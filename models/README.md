# Modèles

Placez votre fichier modèle `.pkl` ici.

## Fichier requis

- **Nom**: `pipeline_model.pkl` (ou modifiez le chemin dans `app/config.py`)
- **Type**: Pipeline scikit-learn
- **Méthode requise**: `predict_proba(X)`
- **Features**: 15 (dans l'ordre défini dans `app/config.py`)
- **Classes**: Binaire [0, 1]

## Format des features

Le modèle doit accepter un array de shape `(1, 15)` avec les features dans cet ordre:

1. SEC.PC.MOY_1_2
2. SEC.SVT.MOY_1_2
3. SEC.HG.MOY_1_2
4. PRE.FRS.MOY_1_2
5. PRE.ANG.MOY_1_2
6. PRE.MAT.MOY_1_2
7. PRE.PC.MOY_1_2
8. PRE.SVT.MOY_1_2
9. PRE.HG.MOY_1_2
10. TER.FRS.MOY_1_2
11. TER.ANG.MOY_1_2
12. TER.MAT.MOY_1_2
13. TER.PC.MOY_1_2
14. TER.SVT.MOY_1_2
15. TER.HG.MOY_1_2
