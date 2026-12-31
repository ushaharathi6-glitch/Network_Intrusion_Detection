
import joblib
import json
import pandas as pd
from pathlib import Path

# Get backend folder path
BASE_DIR = Path(__file__).resolve().parent

# Load trained model
MODEL_PATH = BASE_DIR / "unishield_model.pkl"
FEATURE_PATH = BASE_DIR / "unishield_features.json"

model = joblib.load(MODEL_PATH)

with open(FEATURE_PATH, "r") as file:
    feature_columns = json.load(file)


def predict_network_traffic(network_data):

    # Convert input into DataFrame
    input_df = pd.DataFrame([network_data])

    # Make sure all model features are present
    input_df = input_df.reindex(
        columns=feature_columns,
        fill_value=0
    )

    # Predict traffic
    prediction = model.predict(input_df)[0]

    if prediction == 1:
        return {
            "status": "Attack",
            "message": "Suspicious network traffic detected"
        }

    return {
        "status": "Normal",
        "message": "Network traffic appears normal"
    }
