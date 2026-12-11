
# Cell 1: Import Libraries and Load Models

from flask import Flask, request, jsonify
import joblib
import pandas as pd

# Create Flask application
app = Flask(__name__)

# Load trained models
regression_model = joblib.load(
    'models/best_regression_model.pkl'
)

gear_model = joblib.load(
    'models/best_gear_type_model.pkl'
)

negotiable_model = joblib.load(
    'models/best_negotiable_model.pkl'
)

# Load classification input features
classification_features = joblib.load(
    'models/classification_features.pkl'
)

print("All models loaded successfully!")




# Cell 2: Create Home Route

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        'message': 'Saudi Used Cars Prediction API',
        'status': 'API is running successfully'
    })




# Cell 3: Price Prediction Endpoint

@app.route('/predict/price', methods=['POST'])
def predict_price():
    try:
        data = request.get_json()

        if not data:
            return jsonify({'error': 'No input data provided'}), 400

        input_data = pd.DataFrame([data])

        prediction = regression_model.predict(input_data)

        return jsonify({
            'predicted_price': float(prediction[0])
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 400



# Cell 4: Gear Type Prediction Endpoint

@app.route('/predict/gear', methods=['POST'])
def predict_gear():
    try:
        data = request.get_json()

        if not data:
            return jsonify({'error': 'No input data provided'}), 400

        input_data = pd.DataFrame(
            [data],
            columns=classification_features
        )

        prediction = gear_model.predict(input_data)

        return jsonify({
            'predicted_gear_type': str(prediction[0])
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 400



# Cell 5: Negotiable Prediction Endpoint

@app.route('/predict/negotiable', methods=['POST'])
def predict_negotiable():
    try:
        data = request.get_json()

        if not data:
            return jsonify({'error': 'No input data provided'}), 400

        input_data = pd.DataFrame(
            [data],
            columns=classification_features
        )

        prediction = negotiable_model.predict(input_data)

        return jsonify({
            'predicted_negotiable': bool(prediction[0])
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 400




# Cell 6: Run Flask Application

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)




