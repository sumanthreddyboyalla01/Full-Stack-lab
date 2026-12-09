class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        try:
            return a / b
        except ZeroDivisionError:
            return "Error: Cannot divide by zero."


def main():
    calc = Calculator()

    while True:
        print("\n=== Simple Calculator ===")
        print("1. Add (+)")
        print("2. Subtract (-)")
        print("3. Multiply (*)")
        print("4. Divide (/)")
        print("5. Exit")

        choice = input("Choose an operation (1-5): ").strip()

        if choice == "5":
            print("Exiting calculator. Goodbye!")
            break

        if choice not in ("1", "2", "3", "4"):
            print("Invalid choice. Please select a number between 1 and 5.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter valid numeric values.")
            continue

        if choice == "1":
            result = calc.add(num1, num2)
        elif choice == "2":
            result = calc.subtract(num1, num2)
        elif choice == "3":
            result = calc.multiply(num1, num2)
        elif choice == "4":
            result = calc.divide(num1, num2)

        print(f"Result: {result}")


if __name__ == "__main__":
    main()
