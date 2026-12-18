# Project Report: Movie Recommendation System

## Objective
Build a beginner-friendly application that recommends movies to a selected user based on rating patterns from similar users.

## Tools
Python, Pandas, scikit-learn and Streamlit.

## Methodology
1. Store sample user–movie ratings in a tabular dataset.
2. Convert the ratings into a user–item matrix.
3. Calculate user similarity using cosine similarity.
4. Estimate ratings for movies the selected user has not rated.
5. Sort the estimated scores and display the top recommendations.

## Output
The Streamlit app displays a ranked list of recommended movies for the selected sample user.

## Limitations
The dataset is intentionally small and illustrative. The project demonstrates the method only; it is not a production recommender and no real-world accuracy claim is made.

## Future improvements
Use a larger public ratings dataset, compare item-based and user-based filtering, evaluate with precision@k/recall@k, and add user login and rating entry.
