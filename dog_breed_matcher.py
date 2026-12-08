#!/usr/bin/env python3
"""Dog Breed Matcher - find the dog breed that fits your lifestyle.

Answer questions about your home, activity level and experience, and get
the best-matching breeds ranked by fit score.
"""

BREEDS = [
    {"name": "Labrador Retriever", "size": "large", "energy": "high",
     "shedding": "high", "kids": "yes", "space": "house", "experience": "beginner",
     "note": "Friendly, loyal and great with children."},
    {"name": "Golden Retriever", "size": "large", "energy": "high",
     "shedding": "high", "kids": "yes", "space": "house", "experience": "beginner",
     "note": "Gentle and patient - a classic family dog."},
    {"name": "French Bulldog", "size": "small", "energy": "low",
     "shedding": "low", "kids": "yes", "space": "apartment", "experience": "beginner",
     "note": "Calm, affectionate and happy in a flat."},
    {"name": "Beagle", "size": "medium", "energy": "high",
     "shedding": "medium", "kids": "yes", "space": "house", "experience": "beginner",
     "note": "Cheerful and curious, but follows its nose everywhere."},
    {"name": "German Shepherd", "size": "large", "energy": "high",
     "shedding": "high", "kids": "yes", "space": "house", "experience": "experienced",
     "note": "Smart and protective - needs training and a job to do."},
    {"name": "Poodle", "size": "medium", "energy": "medium",
     "shedding": "low", "kids": "yes", "space": "apartment", "experience": "beginner",
     "note": "Very clever and low-shedding - good for allergy-prone homes."},
    {"name": "Border Collie", "size": "medium", "energy": "high",
     "shedding": "medium", "kids": "no", "space": "house", "experience": "experienced",
     "note": "The smartest breed - needs hours of activity and training daily."},
    {"name": "Pug", "size": "small", "energy": "low",
     "shedding": "high", "kids": "yes", "space": "apartment", "experience": "beginner",
     "note": "A clownish lap dog that loves people and short walks."},
    {"name": "Siberian Husky", "size": "large", "energy": "high",
     "shedding": "high", "kids": "yes", "space": "house", "experience": "experienced",
     "note": "Energetic escape artist that needs lots of exercise."},
    {"name": "Cavalier King Charles Spaniel", "size": "small", "energy": "low",
     "shedding": "medium", "kids": "yes", "space": "apartment", "experience": "beginner",
     "note": "Sweet, gentle and happiest curled up beside you."},
]


def match(preferences):
    """Score each breed against the user's preferences; return top 3."""
    scored = []
    for b in BREEDS:
        score = 0
        if b["size"] == preferences["size"]:
            score += 25
        if b["energy"] == preferences["energy"]:
            score += 25
        if b["shedding"] == preferences["shedding"]:
            score += 15
        if b["kids"] == preferences["kids"]:
            score += 15
        if b["space"] == preferences["space"] or b["space"] == "house":
            score += 10
        if b["experience"] == preferences["experience"] or preferences["experience"] == "experienced":
            score += 10
        scored.append((score, b))
    scored.sort(key=lambda item: item[0], reverse=True)
    return scored[:3]


def ask(question, options):
    while True:
        answer = input(f"{question} ({'/'.join(options)}): ").strip().lower()
        if answer in options:
            return answer
        print(f"Please choose one of: {', '.join(options)}")


def match_flow():
    print("\n--- Find Your Breed ---")
    prefs = {
        "size": ask("Preferred size", ["small", "medium", "large"]),
        "energy": ask("How active are you", ["low", "medium", "high"]),
        "shedding": ask("How much shedding can you handle", ["low", "medium", "high"]),
        "kids": ask("Do you have young children", ["yes", "no"]),
        "space": ask("Where do you live", ["apartment", "house"]),
        "experience": ask("Your dog experience", ["beginner", "experienced"]),
    }
    print("\nYour best matches:")
    for score, b in match(prefs):
        print(f"\n{b['name']} - {score}% fit")
        print(f"  Size: {b['size']}, Energy: {b['energy']}, Shedding: {b['shedding']}")
        print(f"  {b['note']}")
    print("\nRemember: always meet a breed in person and consider adoption first.")


def list_breeds():
    print("\n--- All Breeds ---")
    for b in BREEDS:
        print(f"{b['name']}: {b['size']}, {b['energy']} energy, {b['shedding']} shedding, "
              f"good with kids: {b['kids']}")


def main():
    print("=== Dog Breed Matcher ===")
    print("Find the dog breed that fits your life.")
    while True:
        print("\n1. Find my breed")
        print("2. List all breeds")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            match_flow()
        elif choice == "2":
            list_breeds()
        elif choice == "0":
            print("Good luck finding your new best friend!")
            break
        else:
            print("Invalid choice - try 1, 2 or 0.")


if __name__ == "__main__":
    main()
