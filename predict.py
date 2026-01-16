import joblib
from feature_extraction import extract_features

# Load trained model
model = joblib.load("phishing_rf_model.pkl")

url = input("Enter URL to check: ")

features = extract_features(url)
result = model.predict([features])

if result[0] == 1:
    print("⚠️ Phishing Website Detected")
else:
    print("✅ Legitimate Website")
