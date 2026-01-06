import joblib

model_path = "model_pipeline.pkl"
model = joblib.load(model_path)

print(f"Type: {type(model)}")

def print_features(obj):
    if hasattr(obj, "feature_names_in_"):
        print("Feature names (feature_names_in_):")
        for i, name in enumerate(obj.feature_names_in_, 1):
            print(f"{i}. {name}")
    elif hasattr(obj, "n_features_in_"):
        print(f"Number of features (n_features_in_): {obj.n_features_in_}")

print_features(model)

# Try inspecting the first step if it's a pipeline
try:
    if hasattr(model, "steps"):
        for step_name, step_obj in model.steps:
            print(f"\nStep: {step_name} ({type(step_obj)})")
            print_features(step_obj)
            # If it's a ColumnTransformer, check its transformers
            if hasattr(step_obj, "transformers_"):
                print("Transformers in ColumnTransformer:")
                for t_name, t_obj, t_cols in step_obj.transformers_:
                    print(f"  - {t_name}: {t_cols}")
except Exception as e:
    print(f"Error during inspection: {e}")
