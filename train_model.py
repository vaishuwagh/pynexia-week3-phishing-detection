from pathlib import Path
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from src.features import extract_features

DATA = Path("data/urls.csv")
MODEL = Path("models/phishing_model.joblib")

def main():
    df = pd.read_csv(DATA)
    if not {"url", "label"}.issubset(df.columns):
        raise ValueError("CSV must contain 'url' and 'label' columns.")
    if df["label"].nunique() != 2:
        raise ValueError("Training data must contain both classes: 0=legitimate, 1=phishing.")
    X = pd.DataFrame([extract_features(u) for u in df["url"].astype(str)])
    y = df["label"].astype(int)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    model = RandomForestClassifier(n_estimators=250, class_weight="balanced", random_state=42)
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    print(f"Accuracy: {accuracy_score(y_test, pred):.3f}")
    print("Confusion matrix (actual rows, predicted columns):")
    print(confusion_matrix(y_test, pred))
    print(classification_report(y_test, pred, target_names=["legitimate", "phishing"], zero_division=0))
    MODEL.parent.mkdir(exist_ok=True)
    joblib.dump(model, MODEL)
    print(f"Saved model to {MODEL}")

if __name__ == "__main__":
    main()
