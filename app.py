import streamlit as st
import pandas as pd
import pickle
import numpy as np


st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)


with open('movie_similarity.pkl', 'rb') as f:
    movie_similarity = pickle.load(f)

movie_titles = pd.read_csv('movie_titles.csv')


st.sidebar.title("About This Project")

st.sidebar.info(
    """
    This Movie Recommendation System uses:

    • Item-Based Collaborative Filtering  
    • Cosine Similarity  
    • Sparse Matrix Optimization  

    Dataset:
    MovieLens Dataset
    """
)

st.sidebar.markdown("---")

st.sidebar.write("### Dataset Statistics")
st.sidebar.write("🎥 Movies: 10,677")
st.sidebar.write("👤 Users: 69,878")
st.sidebar.write("⭐ Ratings: 10 Million+")


st.title("🎬 Movie Recommendation System")

st.markdown(
    """
    Discover movies similar to your favorites using collaborative filtering and cosine similarity.
    """
)

st.markdown("---")


selected_movie = st.selectbox(
    "Search or Select a Movie",
    movie_titles['title'].values
)


def recommend_similar_movies(movie_name, n_recommendations=10):

    movie_id = movie_titles[
        movie_titles['title'] == movie_name
    ]['movie_id'].values[0]

    similarity_scores = movie_similarity[movie_id].toarray().flatten()

    similar_movie_indices = np.argsort(similarity_scores)[::-1][1:n_recommendations + 1]

    recommendations = movie_titles[
        movie_titles['movie_id'].isin(similar_movie_indices)
    ].copy()

    recommendations['similarity_score'] = recommendations['movie_id'].apply(
        lambda x: similarity_scores[x]
    )

    recommendations = recommendations.sort_values(
        by='similarity_score',
        ascending=False
    )

    return recommendations


if st.button("Recommend Movies"):

    with st.spinner("Generating recommendations..."):

        recommendations = recommend_similar_movies(selected_movie)

        st.markdown("## Recommended Movies")

        cols = st.columns(2)

        for idx, (_, row) in enumerate(recommendations.iterrows()):

            with cols[idx % 2]:

                with st.container(border=True):

                    st.markdown(f"### 🎬 {row['title']}")

                    st.write(
                        f"Similarity Score: **{row['similarity_score']:.3f}**"
                    )

                    st.caption(
                        "Recommended based on user rating similarity patterns."
                    )


st.markdown("---")

st.caption(
    "Built using Collaborative Filtering, Cosine Similarity, Sparse Matrices, and Streamlit."
)