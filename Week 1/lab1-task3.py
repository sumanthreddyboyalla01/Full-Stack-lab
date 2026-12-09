FILENAME = "todos.txt"


def load_todos():
    """Reads existing to-dos from the file into a list of strings."""
    todos = []
    try:
        with open(FILENAME, "r") as file:
            # Read each line and strip the trailing newline character '\n'
            todos = [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        # Gracefully handle the first run when todos.txt doesn't exist yet
        pass
    except IOError as e:
        print(f"Error reading file: {e}")
    return todos


def save_todos(todos):
    """Saves the current list of to-do strings to todos.txt."""
    try:
        with open(FILENAME, "w") as file:
            for item in todos:
                file.write(item + "\n")
    except IOError as e:
        print(f"Error saving to file: {e}")


def add_todo(todos):
    """Prompts the user for a to-do item, appends it, and saves the list."""
    task = input("Enter a new to-do item: ").strip()
    if not task:
        print("To-do item cannot be empty.")
        return

    todos.append(task)
    save_todos(todos)
    print(f"Added and saved: '{task}'")


def view_todos():
    """Reads and displays all items directly from todos.txt."""
    print("\n--- Your To-Do List ---")
    try:
        with open(FILENAME, "r") as file:
            items = [line.strip() for line in file if line.strip()]
            
            if not items:
                print("Your to-do list is empty.")
            else:
                for index, item in enumerate(items, start=1):
                    print(f"{index}. {item}")
                    
    except FileNotFoundError:
        print("No to-do file found yet. Add an item first to create it!")
    except IOError as e:
        print(f"Error reading file: {e}")


def main():
    # Load existing items at startup so previous tasks aren't overwritten
    todos = load_todos()

    while True:
        print("\n=== To-Do List Manager ===")
        print("1. Add To-Do")
        print("2. View To-Dos")
        print("3. Exit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            add_todo(todos)
        elif choice == "2":
            view_todos()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
