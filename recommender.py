from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ──────────────────────────────────────────────
# 🔧 BUILD THE RECOMMENDER
# ──────────────────────────────────────────────

def build_recommender(df):
    """
    Takes a DataFrame with a 'tags' column.
    Returns a TF-IDF similarity matrix.
    """
    tfidf = TfidfVectorizer()
    matrix = tfidf.fit_transform(df["tags"])
    return matrix


# ──────────────────────────────────────────────
# 🔍 GET RECOMMENDATIONS
# ──────────────────────────────────────────────

def get_recommendations(title, df, matrix, top_n=3):
    """
    Given a title, returns top_n most similar titles
    from the DataFrame using cosine similarity.
    Returns None if the title isn't found.
    """
    titles = df["title"].str.lower().tolist()
    query  = title.strip().lower()

    if query not in titles:
        return None

    idx    = titles.index(query)
    scores = cosine_similarity(matrix[idx], matrix).flatten()
    scores[idx] = 0  # exclude the item itself

    top_indices = scores.argsort()[::-1][:top_n]
    return df.iloc[top_indices]["title"].tolist()
