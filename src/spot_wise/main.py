import json
from pathlib import Path

data_path = Path(__file__).parent / "data" / "spots.json"

with open(data_path, "r", encoding="utf-8") as file:
    spots = json.load(file)

categories = sorted({spot["category"] for spot in spots})
areas = sorted({spot["zone"] for spot in spots})

LINE = "=" * 50


def clear_screen():
    # 2J clears the screen, 3J clears scrollback, H moves the cursor to the top
    print("\033[2J\033[3J\033[H", end="", flush=True)


def print_header(title):
    print(f"\n{LINE}\n{title.center(50)}\n{LINE}\n")


def print_matches(matches):
    if not matches:
        print("\nNo matches found.")
        return
    print(f"Found {len(matches)} match(es):\n")
    for i, spot in enumerate(matches, start=1):
        print(f"{i}. {spot['name']}")
        print(f"   Category: {spot['category']}")
        print(f"   Zone: {spot['zone']}")
        print(f"   Location: {spot['location']}")
        print(f"   Description: {spot['description']}\n")


def choose(options, prompt):
    """Show a numbered menu and return the chosen option, or None if invalid."""
    for i, option in enumerate(options, start=1):
        print(f"[{i}] {option}")
    choice = input(f"\n{prompt}")
    if choice.isdigit() and 1 <= int(choice) <= len(options):
        return options[int(choice) - 1]
    print("Invalid choice.")
    return None


MAIN_MENU = """
========================================
                SPOTWISE
        YOUR ABUJA SPOTS FINDER
========================================

MAIN MENU
----------------------------------------

[1] View all places
[2] Search for a place
[3] Browse by category
[4] Explore by area
[5] Search by keyword

[6] Exit

----------------------------------------
"""


def main():
    clear_screen()

    while True:
        print(MAIN_MENU)
        option = input("Select an option (1-6): ")
        if option == "1":
            clear_screen()
            print("\nAll Places:\n")
            for spot in spots:
                print(f"- {spot['name']} ({spot['category']}) - {spot['zone']}")

            input("\nPress Enter to return to menu...")
            clear_screen()

        elif option == "2":
            clear_screen()
            search_name = input("Enter the name of the place to search: ").strip().lower()
            matches = [spot for spot in spots if search_name in spot["name"].lower()]
            print_header("SEARCH RESULTS")
            print_matches(matches)

            input("\nPress Enter to return to menu...")
            clear_screen()

        elif option == "3":
            clear_screen()
            print_header("BROWSE CATEGORIES")
            selected = choose(categories, "Select a category by number: ")
            if selected:
                print_header(f"SPOTS IN CATEGORY: {selected}")
                for spot in spots:
                    if spot["category"] == selected:
                        print(f"• {spot['name']} located at: {spot['location']}")

            input("\nPress Enter to return to menu...")
            clear_screen()

        elif option == "4":
            clear_screen()
            print_header("EXPLORE AREAS")
            selected = choose(areas, "Select an area by number: ")
            if selected:
                print_header(f"SPOTS IN AREA: {selected}")
                for spot in spots:
                    if spot["zone"] == selected:
                        print(f"• {spot['name']} located at: {spot['location']}")

            input("\nPress Enter to return to menu...")
            clear_screen()

        elif option == "5":
            clear_screen()
            keyword = input("Enter a keyword to search for: ").strip().lower()
            matches = [
                spot
                for spot in spots
                if keyword in spot["name"].lower()
                or keyword in spot["category"].lower()
                or keyword in spot["zone"].lower()
                or keyword in spot["description"].lower()
            ]
            print_header(f"SEARCH RESULTS FOR KEYWORD: {keyword}")
            print_matches(matches)

            input("\nPress Enter to return to menu...")
            clear_screen()

        elif option == "6":
            clear_screen()
            print("Exiting the program. Goodbye!")
            break

        else:
            print("Invalid option. Please select a number between 1 and 6.")
            input("\nPress Enter to return to menu...")
            clear_screen()


if __name__ == "__main__":
    main()
