# Movie Recommendation System

A beginner-friendly collaborative-filtering demo built with Python, Pandas, scikit-learn and Streamlit.

## Features
- Sample user–movie ratings matrix
- User-based collaborative filtering with cosine similarity
- Ranked recommendations for movies the selected user has not rated
- Interactive Streamlit interface

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Method
The app converts ratings into a user–item matrix, computes cosine similarity between users, and estimates preference for unseen movies using similarity-weighted ratings.

## Dataset note
The included ratings are small illustrative sample data for demonstrating the algorithm. They are not real user data and should not be used to claim production recommendation quality.
