import streamlit as st
import joblib
import pandas as pd
from pathlib import Path
from src.features import extract_features

MODEL_PATH = Path("models/phishing_model.joblib")

st.set_page_config(page_title="PhishGuard | URL Checker", page_icon="🛡️", layout="centered")
st.title("🛡️ PhishGuard")
st.caption("Machine-learning based phishing URL screening — educational prototype")
st.write("Paste a URL to estimate whether its structure resembles phishing URLs in the training data.")

if not MODEL_PATH.exists():
    st.warning("Model not found. Run `python train_model.py` in the project folder first.")
    st.stop()

model = joblib.load(MODEL_PATH)
url = st.text_input("Website URL", placeholder="https://example.com")
if st.button("Analyze URL", type="primary"):
    if not url.strip():
        st.error("Enter a URL first.")
    else:
        try:
            features = extract_features(url.strip())
            feature_row = pd.DataFrame([features])
            prediction = int(model.predict(feature_row)[0])
            probabilities = model.predict_proba(feature_row)[0]
            phishing_probability = float(probabilities[1])
            if prediction == 1:
                st.error(f"Potential phishing URL — model score: {phishing_probability:.1%}")
            else:
                st.success(f"Likely legitimate URL — model phishing score: {phishing_probability:.1%}")
            st.caption("This is a screening aid, not a guarantee. Never enter passwords or payment details on a site solely because this tool says it is likely safe.")
            with st.expander("Features extracted"):
                st.json(features)
        except Exception as exc:
            st.error(f"Could not analyze this input: {exc}")
