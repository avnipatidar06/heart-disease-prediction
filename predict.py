import joblib
import pandas as pd
from pathlib import Path

# ============================================================
# Load Model Files
# ============================================================

MODEL_DIR = Path(__file__).parent / "model"

MODEL_PATH = MODEL_DIR / "heart_disease_model.pkl"
FEATURE_PATH = MODEL_DIR / "feature_names.pkl"
INFO_PATH = MODEL_DIR / "model_info.pkl"

# Load model and metadata
model = joblib.load(MODEL_PATH)
feature_names = joblib.load(FEATURE_PATH)
model_info = joblib.load(INFO_PATH)

print("✅ Model loaded successfully")


# ============================================================
# Prediction Function
# ============================================================

def predict_heart_disease(user_data):
    """
    Predict heart disease from user input.

    Parameters
    ----------
    user_data : dict
        Dictionary containing the patient's information.

    Returns
    -------
    prediction : int
        0 -> No Heart Disease
        1 -> Heart Disease

    confidence : float
        Confidence of the predicted class.

    probability : numpy.ndarray
        Probability for both classes.
        probability[0] -> No Heart Disease
        probability[1] -> Heart Disease
    """

    # Convert dictionary to DataFrame
    input_df = pd.DataFrame([user_data])

    # Ensure correct feature order
    input_df = input_df[feature_names]

    # Make prediction
    prediction = model.predict(input_df)[0]

    # Prediction probabilities
    probability = model.predict_proba(input_df)[0]

    # Confidence of predicted class
    confidence = probability[prediction]

    return prediction, confidence, probability