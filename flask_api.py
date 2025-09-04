from flask import Flask, request, jsonify
import joblib, pickle
import pandas as pd
import os

# Initialize Flask app:
app = Flask(__name__)

# Load encoder & model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Load encoder
with open(os.path.join(BASE_DIR, "leave_one_out_encoder.pkl"), "rb") as file:
    encoder = pickle.load(file)

# Load model
with open(os.path.join(BASE_DIR, "random_forest_model.pkl"), "rb") as file:
    model = pickle.load(file)


@app.route('/')
def home():
    return "Welcome to the SafeBite - AI-powered Allergen Detection API!"


@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get JSON input
        data = request.get_json()

        # Convert JSON → DataFrame
        input_data = pd.DataFrame([data])

        # --- Separate categorical & numeric columns ---
        categorical_columns = input_data.select_dtypes(include=['object']).columns
        numeric_columns = input_data.select_dtypes(exclude=['object']).columns

        # Encode categoricals
        input_data_encoded = loaded_encoder.transform(input_data[categorical_columns])

        # Combine numeric + encoded categorical
        final_input = pd.concat([input_data[numeric_columns].reset_index(drop=True),
                                 input_data_encoded.reset_index(drop=True)], axis=1)

        # Make prediction
        prediction = loaded_model.predict(final_input)[0]

        # Human-readable message
        result = "This product contains allergens" if prediction == 0 else "This product does not contain allergens"

        return jsonify({
            "prediction": int(prediction),   # raw 0/1
            "result": result                 # readable
        })

    except Exception as e:
        return jsonify({"error": str(e)})


if __name__ == '__main__':
    app.run(debug=True)
