# -----------------------------
# training.py
# -----------------------------
import pandas as pd
from processed import processing
import pickle
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split


def train_model(
        df,
        model_path="blood_units_model.pkl",
        encoder_path="region_encoder.pkl",
        mapping_path="region_mapping.pkl"
):
    """
    Train RandomForest model and save model, encoder, mapping.
    """


    # Clean data
    df['units'] = df['units'].fillna(1)
    df = df[['year', 'region', 'units']]

    # Encode region
    le = LabelEncoder()
    df['region_encoded'] = le.fit_transform(df['region'])

    # Create mapping
    region_mapping = {
        region: int(code)
        for region, code in zip(le.classes_, le.transform(le.classes_))
    }

    # Features / target
    X = df[['year', 'region_encoded']]
    y = df['units']

    # Train-test split
    X_train, _, y_train, _ = train_test_split(
        X, y, test_size=0.2, shuffle=False
    )

    # Train the model
    model = RandomForestRegressor(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)

    # Save model + encoder + mapping
    pickle.dump(model, open(model_path, "wb"))
    pickle.dump(le, open(encoder_path, "wb"))
    pickle.dump(region_mapping, open(mapping_path, "wb"))

    print("\nTraining completed successfully.")
    print("Saved model to:", model_path)
    print("Saved encoder to:", encoder_path)
    print("Saved mapping to:", mapping_path)

df=processing()
train_model(df)