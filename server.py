from flask import Flask, render_template, request, jsonify
import joblib
from feature_extraction import extract_features

app = Flask(__name__)

# Load model safely
try:
    model = joblib.load("phishing_rf_model.pkl")
except:
    model = None
    print("❌ Model file not found")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    if model is None:
        return jsonify({"error": "Model not loaded"})

    data = request.get_json()
    url = data.get("url")

    features = extract_features(url)
    prediction = model.predict([features])[0]

    return jsonify({
        "prediction": int(prediction)
    })

if __name__ == "__main__":
    app.run(debug=True)
