import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib
from feature_extraction import extract_features

# Load dataset
data = pd.read_csv("dataset.csv")
X = data['url'].apply(lambda x: extract_features(x))
X = list(X)
y = data['label']

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train Random Forest
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

print("Model Accuracy:", model.score(X_test, y_test) * 100, "%")

# Save model
joblib.dump(model, "phishing_rf_model.pkl")
print("Model saved successfully!")
