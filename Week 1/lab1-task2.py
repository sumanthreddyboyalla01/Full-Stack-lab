def add_expense(expenses):
    description = input("Enter the description of expense: ")
    try:
        amount = float(input("Enter the expense amount: "))
        if amount <= 0:
            raise ValueError("Expense amount must be a positive number.")
    except ValueError as e:
        print(f"Invalid input: {e}")
    else:
        expenses.append((description, amount))
        print(f"Added '{description}' for ₹{amount:.2f}")


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\n--- Your Expenses ---")
    for index, (description, amount) in enumerate(expenses, start=1):
        print(f"{index}. {description}: ₹{amount:.2f}")


def calculate_total(expenses):
    total = 0
    for description, amount in expenses:
        total += amount
    print(f"\nTotal spent: ₹{total:.2f}")


def main():
    expenses = []

    while True:
        print("\n=== Daily Expense Tracker ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Total Spent")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            calculate_total(expenses)
        elif choice == "4":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")


# Run the program
if __name__ == "__main__":
    main()
