import streamlit as st
import joblib
from feature_extraction import extract_features

# Page config
st.set_page_config(
    page_title="Phishing Detection System",
    page_icon="🔐",
    layout="centered"
)

# Load model
model = joblib.load("phishing_rf_model.pkl")

# UI Title
st.markdown("<h1 style='text-align: center;'>🔐 Phishing Website Detection</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>Detect whether a URL is Safe or Phishing using AI</p>", unsafe_allow_html=True)

st.divider()

# URL Input
url = st.text_input("🌐 Enter Website URL", placeholder="https://example.com")

# Predict Button
if st.button("🔍 Check Website"):
    if url == "":
        st.warning("Please enter a URL")
    else:
        features = extract_features(url)
        result = model.predict([features])

        if result[0] == 1:
            st.error("⚠️ This is a PHISHING website!")
        else:
            st.success("✅ This is a LEGITIMATE website")

# Footer
st.divider()
st.markdown(
    "<center>Made by Final Year Student | Random Forest ML Model</center>",
    unsafe_allow_html=True
)
