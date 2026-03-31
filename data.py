import pandas as pd

# ──────────────────────────────────────────────
# 🎬 MOVIES DATASET
# ──────────────────────────────────────────────

movies = pd.DataFrame([
    {"title": "Inception",                   "tags": "sci-fi thriller mystery dream action"},
    {"title": "The Dark Knight",             "tags": "action thriller crime superhero dark"},
    {"title": "Interstellar",                "tags": "sci-fi space adventure drama emotional"},
    {"title": "The Matrix",                  "tags": "sci-fi action thriller dystopia reality"},
    {"title": "Parasite",                    "tags": "thriller drama dark social class crime"},
    {"title": "Forrest Gump",                "tags": "drama romance history comedy emotional"},
    {"title": "The Shawshank Redemption",    "tags": "drama hope prison friendship emotional"},
    {"title": "Pulp Fiction",                "tags": "crime thriller dark humor violence"},
    {"title": "Spirited Away",               "tags": "animation fantasy adventure family magical"},
    {"title": "Get Out",                     "tags": "horror thriller mystery social dark"},
    {"title": "The Godfather",               "tags": "crime drama family power dark classic"},
    {"title": "Whiplash",                    "tags": "drama music passion ambition intense"},
    {"title": "Joker",                       "tags": "drama thriller dark crime superhero"},
    {"title": "Avengers Endgame",            "tags": "action adventure superhero sci-fi epic"},
    {"title": "The Prestige",                "tags": "thriller mystery drama magic dark"},
])

# ──────────────────────────────────────────────
# 📚 BOOKS DATASET
# ──────────────────────────────────────────────

books = pd.DataFrame([
    {"title": "Dune",                        "tags": "sci-fi adventure politics desert epic"},
    {"title": "1984",                        "tags": "dystopia sci-fi thriller politics dark"},
    {"title": "The Hitchhiker's Guide",      "tags": "sci-fi comedy adventure humor"},
    {"title": "Harry Potter",                "tags": "fantasy adventure magic school friendship"},
    {"title": "The Alchemist",               "tags": "adventure philosophy inspirational journey"},
    {"title": "Gone Girl",                   "tags": "thriller mystery crime dark suspense"},
    {"title": "Sapiens",                     "tags": "history non-fiction science humanity"},
    {"title": "The Great Gatsby",            "tags": "drama romance classic social history"},
    {"title": "Atomic Habits",               "tags": "self-help productivity non-fiction"},
    {"title": "The Name of the Wind",        "tags": "fantasy adventure magic epic story"},
    {"title": "Brave New World",             "tags": "dystopia sci-fi dark society classic"},
    {"title": "The Hunger Games",            "tags": "dystopia action adventure sci-fi thriller"},
    {"title": "Rich Dad Poor Dad",           "tags": "self-help finance non-fiction money"},
    {"title": "The Hobbit",                  "tags": "fantasy adventure magic classic epic"},
    {"title": "Think and Grow Rich",         "tags": "self-help productivity non-fiction success"},
])
