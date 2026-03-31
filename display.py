# ──────────────────────────────────────────────
# 🖥️ DISPLAY MODULE — all terminal UI goes here
# ──────────────────────────────────────────────

def show_welcome():
    """Print the welcome banner."""
    print("\n🎬📚 Welcome to the Movie & Book Recommender!")
    print("=" * 45)


def show_menu():
    """Print the main menu and return the user's choice."""
    print("\nWhat would you like?")
    print("  1. 🎬 Movie recommendations")
    print("  2. 📚 Book recommendations")
    print("  3. ❌ Quit")
    return input("\nEnter choice (1/2/3): ").strip()


def show_items(df, label):
    """Print all available titles in a DataFrame."""
    print(f"\n{label} Available titles:")
    for title in df["title"]:
        print(f"   - {title}")


def ask_title(label):
    """Ask the user to enter a title they liked."""
    return input(f"\nEnter a {label} you liked: ")


def show_recommendations(title, recs, emoji):
    """Print the recommended titles."""
    print(f"\n✅ Because you liked '{title}', try:")
    for r in recs:
        print(f"   {emoji} {r}")


def show_not_found():
    """Print error when title is not found."""
    print("❌ Title not found. Check the spelling and try again!")


def show_invalid():
    """Print error for invalid menu choice."""
    print("⚠️  Invalid choice. Please enter 1, 2, or 3.")


def show_goodbye():
    """Print goodbye message."""
    print("\nHappy watching & reading! 👋\n")
