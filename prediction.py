# -----------------------------
# predict.py
# -----------------------------
import pandas as pd
import pickle


def load_components(
        model_path="blood_units_model.pkl",
        encoder_path="region_encoder.pkl",
        mapping_path="region_mapping.pkl"
):
    """Load model, encoder, mapping."""
    model = pickle.load(open(model_path, "rb"))
    encoder = pickle.load(open(encoder_path, "rb"))
    mapping = pickle.load(open(mapping_path, "rb"))

    return model, encoder, mapping


def predict_units( region,year="2026",
                  model_path="blood_units_model.pkl",
                  encoder_path="region_encoder.pkl",
                  mapping_path="region_mapping.pkl"):
    """
    Predict number of units for given year and region.
    """

    # Load saved components
    model, encoder, mapping = load_components(
        model_path, encoder_path, mapping_path
    )

    # Encode region
    if region not in mapping:
        raise ValueError(
            f"Region '{region}' not in training data. "
            f"Available: {list(mapping.keys())}"
        )

    region_encoded = encoder.transform([region])[0]

    # Create input for model
    X_new = pd.DataFrame([{
        "year": year,
        "region_encoded": region_encoded
    }])

    # Predict
    prediction = model.predict(X_new)[0]
    return prediction



print(round(predict_units(region="Hyderabad")))