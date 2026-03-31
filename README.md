# recommendation
A terminal-based Movie &amp; Book Recommender in Python that suggests titles by similarity, mood, and personal ratings using TF-IDF and Cosine Similarity.
# 🎬📚 Movie & Book Recommender

A terminal-based recommender system built in Python using Machine Learning.
Enter a movie or book you liked, your current mood, or rate titles — and get
personalised recommendations instantly.

## 🚀 Features
- 🎬 Movie recommendations based on a title you liked
- 📚 Book recommendations based on a title you liked
- 🎭 Search by mood (dark, happy, romantic, motivated and more)
- ⭐ Rate movies and books out of 5 stars
- 🎯 Personalized recommendations based on your ratings
- 📋 View all your saved ratings

## 🧠 How It Works
- Each movie and book has a set of tags (genre, vibe, keywords)
- TF-IDF converts those tags into numbers
- Cosine Similarity finds the most similar titles
- Ratings are saved locally to a ratings.json file
- Highly rated titles (4-5 stars) are used to generate personal recommendations

## 📁 Project Structure
- data.py        — movies and books dataset with tags
- recommender.py — TF-IDF and cosine similarity logic
- mood.py        — mood and genre search
- ratings.py     — save ratings and generate personal recs
- display.py     — all terminal UI and printing
- main.py        — entry point, runs everything

## ⚙️ How to Run
pip install pandas scikit-learn
python3 main.py

## 🛠️ Built With
- Python 3
- pandas
- scikit-learn
