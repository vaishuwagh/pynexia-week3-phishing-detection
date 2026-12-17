# Week 3 Project Report: AI-Based Phishing Detection System

## Objective
Build a machine-learning classifier that screens URL strings and predicts whether their patterns resemble phishing URLs or legitimate URLs.

## Tools
Python, pandas, scikit-learn, Joblib, Streamlit.

## Workflow
Data collection → cleaning/schema validation → URL feature extraction → stratified train/test split → Random Forest training → evaluation → interactive prediction interface.

## Features
URL length, hostname length, path length, dot count, hyphen count, `@` count, digit count, IP-address host indicator, HTTPS indicator, subdomain count, query length, and suspicious keyword count.

## Model
A class-weighted Random Forest classifier with 250 trees. The model is evaluated on a held-out test set. Run `python train_model.py` to generate the actual metrics for the included demo dataset.

## Results
Insert the metrics printed by `train_model.py` here after running the experiment. The included dataset is deliberately small and illustrative; its scores must not be interpreted as real-world performance.

## Conclusion
The project demonstrates an end-to-end ML workflow and a basic URL-screening interface. Reliable deployment would require a large, verified, current dataset and more rigorous evaluation.
