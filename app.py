import os
import sqlite3
import pickle
import requests
from flask import Flask, render_template, request, jsonify

app = Flask(__name__, template_folder='templates', static_folder='static')

API_KEY = "480f22b34832284ef4155ee76181d1db"

# Market Values and Cultivation Tips for the model's outputs
CROP_INFO = {
    "rice": {"market": "₹2,500 - ₹3,000 / Quintal", "tips": "Maintain 5cm water depth; use urea in split doses."},
    "maize": {"market": "₹1,800 - ₹2,200 / Quintal", "tips": "Avoid waterlogging; ensure high Nitrogen during growth."},
    "orange": {"market": "₹4,000 - ₹6,000 / Quintal", "tips": "Well-drained soil required; prune regularly for better yield."},
    "default": {"market": "Varies by season", "tips": "Follow regional agricultural guidance."}
}

try:
    with open('model.pkl', 'rb') as f:
        model = pickle.load(f)
except Exception as e:
    print(f"CRITICAL: Model loading failed: {e}")

def get_db_connection():
    conn = sqlite3.connect('agriculture.db')
    conn.row_factory = sqlite3.Row
    return conn

def get_real_time_weather(city_name):
    # API query specifically for Indian districts
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city_name},IN&appid={API_KEY}&units=metric"
    try:
        response = requests.get(url, timeout=5).json()
        if response.get("cod") == 200:
            return {
                "temp": response['main']['temp'],
                "humidity": response['main']['humidity'],
                "rainfall": response.get('rain', {}).get('1h', 100.0)
            }
        return {"temp": 28.0, "humidity": 70.0, "rainfall": 100.0}
    except:
        return {"temp": 28.0, "humidity": 70.0, "rainfall": 100.0}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_averages', methods=['GET'])
def get_averages():
    # ... (database logic)
    weather = get_real_time_weather(district)
    
    # Standardize the keys for the Frontend
    return jsonify({
        "N": soil['avg_n'], "P": soil['avg_p'], "K": soil['avg_k'], "ph": soil['avg_ph'],
        "temp": weather['temp'],        # Must match 'temp' in JS
        "humidity": weather['humidity'], # Must match 'humid' in JS
        "rainfall": weather['rainfall']  # Must match 'rain' in JS
    })

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    try:
        # EXACT FEATURE ORDER: N, P, K, temp, humidity, ph, rain
        features = [
            float(data.get('N', 0)), float(data.get('P', 0)), float(data.get('K', 0)),
            float(data.get('temperature', 28)), float(data.get('humidity', 70)),
            float(data.get('ph', 6.5)), float(data.get('rainfall', 100))
        ]
        crop = str(prediction_raw).lower()
        info = CROP_INFO.get(crop, CROP_INFO['default'])
        
        return jsonify({
        'recommendation': crop.capitalize(),
        'market': info['market'],
        'tips': info['tips']
    })
    except Exception as e:
        print(f"Prediction Error: {e}")
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=8080)