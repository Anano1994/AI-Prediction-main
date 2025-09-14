from flask import Blueprint, request, jsonify
from model.predictor import (
    predict_price_neural,
    predict_price_forest,
    train_and_save_model,
)
import time

predict_bp = Blueprint('predict', __name__)

@predict_bp.route('/predict/neural', methods=['POST'])
def predict_neural():
    try:
        input_data = request.get_json()
        prediction = predict_price_neural(input_data)
        return jsonify({'price': prediction, 'model_type': 'neural'})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@predict_bp.route('/predict/forest', methods=['POST'])
def predict_forest():
    try:
        input_data = request.get_json()
        prediction = predict_price_forest(input_data)
        return jsonify({'price': prediction, 'model_type': 'random_forest'})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@predict_bp.route('/train', methods=['POST'])
def train_model():
    try:
        start_time = time.time()
        selected_model = request.json.get('modelType', 'neural')
        train_and_save_model(selected_model)
        duration = round(time.time() - start_time, 2)
        return jsonify({'status': f'{selected_model.replace("_", " ").title()} model trained in {duration} seconds'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500
