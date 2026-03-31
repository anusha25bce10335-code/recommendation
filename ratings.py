import json
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ──────────────────────────────────────────────
# ⭐ RATINGS MODULE — rate items & get personal recs
# ──────────────────────────────────────────────

RATINGS_FILE = "ratings.json"


# ── Load & Save ────────────────────────────────

def load_ratings():
    """Load ratings from file. Returns a dict like {'Inception': 5, 'Dune': 4}"""
    if os.path.exists(RATINGS_FILE):
        with open(RATINGS_FILE, "r") as f:
            return json.load(f)
    return {}


def save_rating(title, rating):
    """Save or update a rating for a title."""
    ratings = load_ratings()
    ratings[title.strip()] = int(rating)
    with open(RATINGS_FILE, "w") as f:
        json.dump(ratings, f, indent=2)
    return ratings


def show_all_ratings():
    """Return all saved ratings sorted by score."""
    ratings = load_ratings()
    if not ratings:
        return None
    return dict(sorted(ratings.items(), key=lambda x: x[1], reverse=True))


# ── Personalized Recommendations ───────────────

def get_personalized_recs(df, matrix, top_n=4):
    """
    Looks at all highly rated items (4+) the user has rated,
    finds similar items from df, and returns top recommendations
    excluding already rated ones.
    """
    ratings = load_ratings()
    if not ratings:
        return None

    # Get titles rated 4 or 5
    liked = [t for t, r in ratings.items() if r >= 4]
    if not liked:
        return None

    titles = df["title"].str.lower().tolist()
    scores = [0.0] * len(df)

    for title in liked:
        title_lower = title.strip().lower()
        if title_lower not in titles:
            continue
        idx = titles.index(title_lower)
        sim = cosine_similarity(matrix[idx], matrix).flatten()
        scores = [scores[i] + sim[i] for i in range(len(scores))]

    # Zero out already rated items
    rated_lower = [t.strip().lower() for t in ratings.keys()]
    for i, t in enumerate(titles):
        if t in rated_lower:
            scores[i] = 0

    top_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:top_n]
    return df.iloc[top_indices]["title"].tolist()
