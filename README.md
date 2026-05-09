# 🎬 Movie Recommendation System

A Movie Recommendation System built using Item-Based Collaborative Filtering, Cosine Similarity, Sparse Matrices, and Streamlit.

## 📌 Problem Statement

With thousands of movies available across different genres and time periods, users often find it difficult to discover movies similar to the ones they already enjoy.

The objective of this project is to build a movie recommendation system using the MovieLens dataset and recommend movies based on user rating similarity patterns using collaborative filtering.

---

## 📊 Dataset

Dataset Used:
MovieLens 10M Dataset

Contents:
- User Ratings
- Movie Titles
- Genres
- Timestamps

---

## ⚙️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- SciPy
- Streamlit

---

## 🧠 Project Approach

This project uses Item-Based Collaborative Filtering.

Steps:
1. Load and preprocess movie rating data
2. Build sparse user-movie interaction matrix
3. Compute cosine similarity between movies
4. Recommend movies based on similarity scores
5. Deploy recommendation system using Streamlit

---

## 📈 Evaluation

The recommendation system was evaluated using RMSE.

Achieved RMSE:
~1.0

---

## 🚀 Streamlit Deployment

Live App:
PASTE_YOUR_STREAMLIT_LINK_HERE

---

## 📷 Application Preview

(Add screenshots here later)

---

## ▶️ How to Run Locally

```bash
pip install -r requirements.txt
```

```bash
python -m streamlit run app.py
```

---

## 📌 Future Improvements

- Add movie posters using TMDb API
- Improve recommendation quality using matrix factorization
- Add genre-based filtering
- Improve UI/UX design
