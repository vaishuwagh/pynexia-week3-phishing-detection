# PhishGuard — AI-Based Phishing URL Detection

A small, explainable machine-learning project that screens URL strings for phishing-like patterns. It extracts lexical and structural features, trains a Random Forest classifier, reports evaluation metrics, and provides a Streamlit interface.

> **Important:** The included CSV is a tiny illustrative/demo dataset with reserved `.invalid` domains and documentation-only IP ranges. It is not a verified real-world benchmark. Do not present its metrics as production performance. For a graded experiment, replace it with a properly sourced, licensed, verified phishing/legitimate URL dataset and document its provenance.

## Features
- URL lexical and structural feature extraction (no URL is visited)
- Random Forest binary classifier (`0 = legitimate`, `1 = phishing`)
- Stratified train/test split and accuracy, precision, recall, F1, confusion matrix
- Streamlit interface for interactive URL screening
- Model saved locally with Joblib

## Project structure
```text
phishing_detection_project/
├── app.py
├── train_model.py
├── src/
│   ├── __init__.py
│   └── features.py
├── data/
│   └── urls.csv
├── models/                 # trained model is created here
├── requirements.txt
└── README.md
```

## Run locally
Python 3.10+ is recommended.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python train_model.py
streamlit run app.py
```

Open the local Streamlit URL shown in the terminal.

## Dataset format
Replace `data/urls.csv` with a CSV containing:
- `url`: URL string
- `label`: `0` for legitimate, `1` for phishing

Use a reputable dataset such as the UCI Machine Learning Repository's phishing website datasets or a verified URL feed. Check dataset licensing, remove duplicates, avoid leakage between train and test sets, and record the dataset version/date. For stronger evaluation, use a time-based or domain-grouped holdout split.

## Methodology
1. Validate the CSV schema and labels.
2. Extract URL length, host/path length, punctuation counts, digit count, HTTPS flag, IP-host flag, subdomain count, query length, and suspicious keyword count.
3. Split data with stratification.
4. Train a class-weighted Random Forest.
5. Evaluate on held-out data using classification metrics and confusion matrix.
6. Save the model and use the same feature extractor at inference time.

## Limitations and safe use
URL-only features can be evaded and may produce false positives/negatives. HTTPS does not mean a site is trustworthy. This prototype does not inspect page content, reputation, DNS, certificates, redirects, or email headers. Never treat a “likely legitimate” result as proof of safety. Do not open suspicious links to test them.

## Suggested improvements
- Add a larger, verified dataset and cross-validation.
- Add a domain-aware or time-based evaluation split.
- Compare Logistic Regression, Random Forest, and Gradient Boosting.
- Add feature importance and ROC-AUC / PR-AUC.
- Add a separate email phishing classifier.
