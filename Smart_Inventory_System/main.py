"""Console application for the Smart Inventory & Asset System."""

from inventory import Inventory
from library_item import Book, Magazine, DigitalMedia


def read_int(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Please enter a valid whole number.")


def read_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt).strip())
            if value > 0:
                return value
            print("Value must be greater than zero.")
        except ValueError:
            print("Please enter a valid number.")


def add_item_menu(inventory):
    print("\n1. Book\n2. Magazine\n3. Digital Media")
    choice = input("Choose item type: ").strip()

    item_id = input("Item ID: ").strip()
    title = input("Title: ").strip()
    year = read_int("Publication year: ")

    if choice == "1":
        item = Book(
            item_id, title, year,
            input("Author: ").strip(),
            read_int("Number of pages: ")
        )
    elif choice == "2":
        item = Magazine(
            item_id, title, year,
            read_int("Issue number: "),
            input("Publisher: ").strip()
        )
    elif choice == "3":
        item = DigitalMedia(
            item_id, title, year,
            input("File format (e.g. PDF, MP4): ").strip(),
            read_positive_float("File size in MB: ")
        )
    else:
        print("Invalid item type.")
        return

    inventory.add_item(item)
    inventory.save()
    print("Item added and saved successfully.")


def show_items(inventory):
    items = inventory.list_items()
    if not items:
        print("\nInventory is empty.")
        return

    print(f"\n--- INVENTORY ({len(inventory)} items) ---")
    # Polymorphism: display_info() behaves according to each object's class.
    for item in items:
        print(item.display_info())


def search_items(inventory):
    keyword = input("Enter title keyword: ").strip()
    results = inventory.search_by_title(keyword)

    if not results:
        print("No matching items found.")
        return

    for item in results:
        print(item.display_info())


def remove_item(inventory):
    item_id = input("Enter item ID to remove: ").strip()
    removed = inventory.remove_item(item_id)
    inventory.save()
    print(f"Removed: {removed}")


def main():
    inventory = Inventory()
    try:
        inventory.load()
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Could not load saved inventory: {error}")
        print("Starting with an empty inventory.")

    while True:
        print("\n========== SMART INVENTORY SYSTEM ==========")
        print("1. Add inventory item")
        print("2. View all items")
        print("3. Search by title")
        print("4. Remove item")
        print("5. Show item details by ID")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        try:
            if choice == "1":
                add_item_menu(inventory)
            elif choice == "2":
                show_items(inventory)
            elif choice == "3":
                search_items(inventory)
            elif choice == "4":
                remove_item(inventory)
            elif choice == "5":
                item_id = input("Enter item ID: ").strip()
                item = inventory.get_item(item_id)
                if item:
                    print(item.display_info())
                    print("Object representation:", repr(item))
                    print("Title length:", len(item))
                else:
                    print("Item not found.")
            elif choice == "6":
                inventory.save()
                print("Inventory saved. Goodbye!")
                break
            else:
                print("Please choose a number from 1 to 6.")
        except (ValueError, TypeError, KeyError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
