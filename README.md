# 🎬 Cineverse AI

> **An AI-powered Movie Recommendation System built using Python, FastAPI, and Streamlit.**

Cineverse AI is a content-based movie recommendation system that suggests similar movies by analyzing metadata such as genres, cast, crew, keywords, and movie descriptions. The project combines a FastAPI backend with an interactive Streamlit frontend to deliver fast and user-friendly movie recommendations.

---

## ✨ Features

- 🎥 Recommend movies similar to a selected movie
- 🎭 Browse recommendations by genre
- ⚡ High-performance FastAPI backend
- 🖥️ Interactive Streamlit web interface
- 🤖 Content-Based Recommendation Engine using Cosine Similarity
- 🔎 Feature extraction using TF-IDF and Count Vectorisation
- 📊 Clean and intuitive user interface
- 🚀 Average recommendation latency of **4.26 ms**
---

## 🛠️ Tech Stack

**Languages & Libraries**

* Python
* Pandas
* NumPy
* Scikit-learn

**Backend**

* FastAPI
* Uvicorn

**Frontend**

* Streamlit

**Dataset**

* TMDB 5000 Movies Dataset

---

## 🧠 Recommendation Algorithm

The recommendation engine follows a **Content-Based Filtering** approach.

Movie metadata such as genres, keywords, cast, crew, and overview are combined into a single feature representation. These features are vectorized using **CountVectorizer**, and **Cosine Similarity** is used to identify and recommend movies with similar characteristics.

---

## 📂 Project Structure

```text
Cineverse-AI/
│
├── backend/
├── frontend/
├── data/
├── models/
├── assets/
├── main.py
├── recommender.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/ruchi315/Cineverse-AI.git
cd Cineverse-AI
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Backend

```bash
uvicorn main:app --reload
```

Backend URL:

```
http://127.0.0.1:8000
```

---

## ▶️ Run the Frontend

```bash
streamlit run frontend/app.py
```

Frontend URL:

```
http://localhost:8501
```

---

## 📊 Dataset

This project uses the **TMDB 5000 Movies Dataset**, which includes:

* Movie metadata
* Genres
* Cast
* Crew
* Keywords
* Movie overviews

---

## 📈 Future Improvements

* Movie posters using the TMDB API
* Search autocomplete
* Hybrid recommendation system
* User authentication
* Personalized recommendations
* Cloud deployment

---

## 👩‍💻 Author

**Khushi Jainth**

B.Tech Engineering Student

Passionate about Artificial Intelligence, Machine Learning, and Deep Learning.
