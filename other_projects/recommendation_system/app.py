import streamlit as st
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="Movie Recommendation System", page_icon="🎬")
st.title("🎬 Movie Recommendation System")
st.write("A small collaborative-filtering demo using user ratings.")

ratings = pd.DataFrame([
    ["Asha","Inception",5],["Asha","Interstellar",5],["Asha","The Matrix",4],["Asha","Titanic",1],["Asha","The Notebook",1],["Asha","Avatar",4],
    ["Ravi","Inception",4],["Ravi","Interstellar",5],["Ravi","The Matrix",5],["Ravi","Titanic",1],["Ravi","The Notebook",2],["Ravi","Avatar",4],
    ["Mina","Titanic",5],["Mina","The Notebook",5],["Mina","La La Land",4],["Mina","Inception",1],["Mina","The Matrix",1],["Mina","Avatar",2],
    ["Dev","Titanic",4],["Dev","The Notebook",4],["Dev","La La Land",5],["Dev","Inception",2],["Dev","Interstellar",1],["Dev","Avatar",2],
    ["Neha","Avatar",5],["Neha","Inception",3],["Neha","Interstellar",4],["Neha","The Matrix",4],["Neha","Titanic",2],["Neha","La La Land",2],
], columns=["user","movie","rating"])

st.subheader("Sample ratings")
st.dataframe(ratings, use_container_width=True, hide_index=True)
user = st.selectbox("Choose a sample user", sorted(ratings.user.unique()))
top_n = st.slider("Number of recommendations", 1, 5, 3)

matrix = ratings.pivot_table(index="user", columns="movie", values="rating").fillna(0)
similarities = cosine_similarity(matrix)
sim = pd.Series(similarities[matrix.index.get_loc(user)], index=matrix.index).drop(user)
user_ratings = matrix.loc[user]
unseen = user_ratings[user_ratings == 0].index
scores = {}
for movie in unseen:
    numerator = sum(sim[u] * matrix.loc[u, movie] for u in sim.index)
    denominator = sum(abs(sim[u]) for u in sim.index if matrix.loc[u, movie] > 0)
    scores[movie] = numerator / denominator if denominator else 0
recommendations = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:top_n]

st.subheader(f"Recommendations for {user}")
if recommendations:
    st.table(pd.DataFrame(recommendations, columns=["Movie", "Predicted preference score"]).round(2))
else:
    st.info("No unseen movies available for this user.")

st.caption("Educational demo: recommendations are based on a small illustrative ratings dataset, not a production catalogue.")
