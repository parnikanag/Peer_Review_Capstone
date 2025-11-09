# ai_business_solution.py
from flask import Flask, request, jsonify
import logging
import pandas as pd
import pickle
import unittest

# -----------------------
# Logging Configuration
# -----------------------
logger = logging.getLogger("AIAppLogger")
logger.setLevel(logging.INFO)
ch = logging.StreamHandler()
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
ch.setFormatter(formatter)
logger.addHandler(ch)

# -----------------------
# Dummy Model
# -----------------------
class DummyModel:
    def predict(self, df):
        # Predict revenue as sum of some dummy features
        return [df['feature1'].sum() * 1.5]

# Save dummy model
MODEL_PATH = 'dummy_model.pkl'
with open(MODEL_PATH, 'wb') as f:
    pickle.dump(DummyModel(), f)

def load_model():
    with open(MODEL_PATH, 'rb') as f:
        model = pickle.load(f)
    return model

def predict(country, target_date, feature1):
    model = load_model()
    df = pd.DataFrame({'country':[country], 'date':[target_date], 'feature1':[feature1]})
    prediction = model.predict(df)[0]
    logger.info(f"Predicted {prediction} for {country} on {target_date}")
    return prediction

# -----------------------
# Flask App
# -----------------------
app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def get_prediction():
    data = request.get_json()
    country = data.get('country')
    target_date = data.get('target_date')
    feature1 = data.get('feature1')

    if not country or not target_date or feature1 is None:
        return jsonify({'error':'Missing required fields'}), 400

    prediction = predict(country, target_date, feature1)
    return jsonify({'prediction': prediction})

# -----------------------
# Unit Tests
# -----------------------
class TestAIApp(unittest.TestCase):
    def test_predict(self):
        result = predict('USA', '2025-12-01', 10)
        self.assertIsInstance(result, float)
        self.assertGreaterEqual(result, 0)

    def test_api_missing_fields(self):
        with app.test_client() as client:
            response = client.post('/predict', json={'country':'USA'})
            self.assertEqual(response.status_code, 400)

# -----------------------
# Run Flask or Tests
# -----------------------
if __name__ == "__main__":
    import sys
    if 'test' in sys.argv:
        unittest.main(argv=['first-arg-is-ignored'], exit=False)
    else:
        app.run(host='0.0.0.0', port=5000, debug=True)
