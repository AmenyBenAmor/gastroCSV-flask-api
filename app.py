from flask import Flask, request, jsonify
import pickle

# Charger modèle et vectorizer
with open('gastro_classifier.pkl', 'rb') as f:
    model = pickle.load(f)

with open('gastro_vectorizer.pkl', 'rb') as f:
    vectorizer = pickle.load(f)

app = Flask(__name__)

@app.route('/')
def home():
    return "✅ Gastro API is running!"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    symptoms = data.get("symptoms")

    if not symptoms:
        return jsonify({'error': 'Please provide symptoms'}), 400

    try:
        vec = vectorizer.transform([symptoms])
        prediction = model.predict(vec)[0]
        confidence = float(max(model.predict_proba(vec)[0]))

        return jsonify({
            'prediction': prediction,
            'confidence': round(confidence, 3)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
