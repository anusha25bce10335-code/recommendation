# ──────────────────────────────────────────────
# 🎭 MOOD MODULE — search by mood or genre
# ──────────────────────────────────────────────

# Mood → keyword mapping
MOOD_MAP = {
    "happy":       ["comedy", "family", "inspirational", "adventure"],
    "sad":         ["emotional", "drama", "romance"],
    "dark":        ["dark", "crime", "thriller", "violence", "dystopia"],
    "excited":     ["action", "adventure", "epic", "superhero"],
    "scared":      ["horror", "mystery", "suspense", "dark"],
    "thoughtful":  ["philosophy", "history", "science", "social", "humanity"],
    "relaxed":     ["animation", "magical", "family", "fantasy"],
    "motivated":   ["self-help", "productivity", "non-fiction", "success"],
    "mysterious":  ["mystery", "thriller", "magic", "dark"],
    "romantic":    ["romance", "drama", "classic", "history"],
}


def get_mood_list():
    """Return all available moods."""
    return list(MOOD_MAP.keys())


def search_by_mood(mood, df, top_n=4):
    """
    Returns top_n items from df that best match the given mood.
    Matches by counting how many mood keywords appear in the item's tags.
    """
    mood = mood.strip().lower()

    if mood not in MOOD_MAP:
        return None

    keywords = MOOD_MAP[mood]

    def score(tags):
        return sum(1 for kw in keywords if kw in tags.lower())

    df = df.copy()
    df["mood_score"] = df["tags"].apply(score)
    top = df[df["mood_score"] > 0].sort_values("mood_score", ascending=False).head(top_n)

    if top.empty:
        return []

    return top["title"].tolist()


def search_by_genre(genre, df, top_n=4):
    """
    Returns top_n items whose tags contain the given genre keyword.
    """
    genre = genre.strip().lower()
    matches = df[df["tags"].str.lower().str.contains(genre)]

    if matches.empty:
        return []

    return matches.head(top_n)["title"].tolist()
