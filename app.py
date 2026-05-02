import streamlit as st
import pandas as pd
import pickle
import numpy as np

# Page config
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

# Load saved files
with open('movie_similarity.pkl', 'rb') as f:
    movie_similarity = pickle.load(f)

movie_titles = pd.read_csv('movie_titles.csv')

# Sidebar
st.sidebar.title("About")

st.sidebar.info(
    """
    This Movie Recommendation System uses:

    - Item-Based Collaborative Filtering
    - Cosine Similarity
    - Sparse Matrix Optimization

    Dataset:
    MovieLens 10M Dataset
    """
)

st.sidebar.markdown("---")

st.sidebar.write("### Dataset Statistics")
st.sidebar.write("🎥 Movies: 10,677")
st.sidebar.write("👤 Users: 69,878")
st.sidebar.write("⭐ Ratings: 10 Million+")

# Main title
st.title("🎬 Movie Recommendation System")

st.markdown(
    """
    Discover movies similar to your favorites using collaborative filtering and cosine similarity.
    """
)

# Movie selection
selected_movie = st.selectbox(
    "Select a movie",
    movie_titles['title'].values
)

# Recommendation function
def recommend_similar_movies(movie_name, n_recommendations=10):

    movie_id = movie_titles[
        movie_titles['title'] == movie_name
    ]['movie_id'].values[0]

    similarity_scores = movie_similarity[movie_id].toarray().flatten()

    similar_movie_indices = np.argsort(similarity_scores)[::-1][1:n_recommendations+1]

    recommendations = movie_titles[
        movie_titles['movie_id'].isin(similar_movie_indices)
    ]

    return recommendations

# Recommend button
if st.button("Recommend"):

    with st.spinner("Generating recommendations..."):

        recommendations = recommend_similar_movies(selected_movie)

        st.subheader("Recommended Movies")

        cols = st.columns(2)

        for idx, (_, row) in enumerate(recommendations.iterrows()):

            with cols[idx % 2]:

              with st.container(border=True):

                  st.markdown(f"### 🎬 {row['title']}")

                  st.write("Recommended based on similarity patterns.")