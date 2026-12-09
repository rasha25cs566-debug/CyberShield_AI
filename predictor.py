
import os
import joblib
import pandas as pd


# Load the trained model
def load_model():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(base_dir, "models", "best_model.pkl")

    if not os.path.exists(model_path):
        raise FileNotFoundError("Model file not found!")

    return joblib.load(model_path)


# Load and validate uploaded CSV
def validate_and_load_csv(uploaded_file):
    try:
        df = pd.read_csv(uploaded_file)

        if df.empty:
            return None, "CSV file is empty"

        return df, "CSV file is valid"

    except Exception as e:
        return None, str(e)


# Predict network traffic
def predict_threats(df):
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))

        # Load training feature names
        train_path = os.path.join(
            base_dir, "prepared_data", "X_train_small.csv"
        )

        training_data = pd.read_csv(train_path, nrows=1)
        expected_columns = training_data.columns.tolist()

        # Check uploaded columns
        if set(df.columns) != set(expected_columns):
            return None, "CSV columns do not match training features"

        # Arrange columns in the correct order
        X_input = df[expected_columns].copy()

        # Load trained model
        model = load_model()

        # Make predictions
        predictions = model.predict(X_input)

        # Create results
        results_df = df.copy()

        results_df["Prediction"] = [
            "Attack" if prediction == 1 else "Normal"
            for prediction in predictions
        ]

        # Calculate statistics
        summary = {
            "total": len(results_df),
            "attacks": int((predictions == 1).sum()),
            "normal": int((predictions == 0).sum())
        }

        return results_df, summary

    except Exception as e:
        return None, str(e)
