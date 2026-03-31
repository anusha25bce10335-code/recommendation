from data import movies, books
from recommender import build_recommender, get_recommendations
from mood import get_mood_list, search_by_mood, search_by_genre
from ratings import save_rating, get_personalized_recs, show_all_ratings
from display import (
    show_welcome, show_items,
    ask_title, show_recommendations,
    show_not_found, show_invalid, show_goodbye
)

# ──────────────────────────────────────────────
# 🖥️ UPDATED MENU
# ──────────────────────────────────────────────

def show_menu():
    print("\nWhat would you like?")
    print("  1. 🎬 Movie recommendations by title")
    print("  2. 📚 Book recommendations by title")
    print("  3. 🎭 Search by mood")
    print("  4. ⭐ Rate a movie or book")
    print("  5. 🎯 Get personalized recommendations")
    print("  6. 📋 View my ratings")
    print("  7. ❌ Quit")
    return input("\nEnter choice (1-7): ").strip()


# ──────────────────────────────────────────────
# 🚀 MAIN — entry point of the program
# ──────────────────────────────────────────────

def main():
    show_welcome()

    # Build similarity matrices once at startup
    movie_matrix = build_recommender(movies)
    book_matrix  = build_recommender(books)

    while True:
        choice = show_menu()

        # ── 1. Movie recommendations by title ──
        if choice == "7":
            show_goodbye()
            break

        elif choice == "1":
            show_items(movies, "🎬")
            title = ask_title("movie")
            recs  = get_recommendations(title, movies, movie_matrix)
            if recs:
                show_recommendations(title, recs, "🎬")
            else:
                show_not_found()

        # ── 2. Book recommendations by title ──
        elif choice == "2":
            show_items(books, "📚")
            title = ask_title("book")
            recs  = get_recommendations(title, books, book_matrix)
            if recs:
                show_recommendations(title, recs, "📚")
            else:
                show_not_found()

        # ── 3. Search by mood ──
        elif choice == "3":
            print(f"\n🎭 Available moods: {', '.join(get_mood_list())}")
            mood     = input("Enter a mood: ").strip()
            category = input("Movies or books? (m/b): ").strip().lower()
            df       = movies if category == "m" else books
            recs     = search_by_mood(mood, df)
            if recs is None:
                print("❌ Mood not recognised! Try one from the list above.")
            elif not recs:
                print("❌ No matches found for that mood.")
            else:
                print(f"\n✅ {mood.capitalize()} picks:")
                emoji = "🎬" if category == "m" else "📚"
                for r in recs:
                    print(f"   {emoji} {r}")

        # ── 4. Rate a movie or book ──
        elif choice == "4":
            title = input("\nEnter the title you want to rate: ").strip()
            while True:
                rating = input("Rate it (1-5): ").strip()
                if rating in ["1", "2", "3", "4", "5"]:
                    break
                print("⚠️  Please enter a number between 1 and 5.")
            save_rating(title, rating)
            stars = "⭐" * int(rating)
            print(f"\n✅ Saved! '{title}' → {stars}")

        # ── 5. Personalized recommendations ──
        elif choice == "5":
            category = input("\nMovies or books? (m/b): ").strip().lower()
            df       = movies if category == "m" else books
            matrix   = movie_matrix if category == "m" else book_matrix
            recs     = get_personalized_recs(df, matrix)
            if recs:
                print("\n🎯 Based on your ratings, you'll love:")
                emoji = "🎬" if category == "m" else "📚"
                for r in recs:
                    print(f"   {emoji} {r}")
            else:
                print("\n❌ No personalized recs yet!")
                print("   Rate at least one movie/book 4 or 5 stars first (option 4).")

        # ── 6. View all ratings ──
        elif choice == "6":
            ratings = show_all_ratings()
            if ratings:
                print("\n📋 Your ratings:")
                for title, score in ratings.items():
                    stars = "⭐" * score
                    print(f"   {stars}  {title}")
            else:
                print("\n❌ You haven't rated anything yet! Use option 4.")

        else:
            show_invalid()


if __name__ == "__main__":
    main()
