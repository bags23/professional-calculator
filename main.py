
# ==========================================================
# PROFESSIONAL CALCULATOR
# Main Application
# ==========================================================

from addition import add
from substraction import subtract
from multiplication import multiply
from division import divide


def display_menu():
    """Display the available calculator operations."""

    print("\n================================")
    print("      PROFESSIONAL CALCULATOR")
    print("================================")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    print("================================")


def get_number(prompt):
    """Get a valid numeric input from the user."""

    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    """Control and run the calculator application."""

    print("Welcome to the Professional Calculator!")

    while True:

        display_menu()

        choice = input("Select an operation (1-5): ").strip()

        if choice == "5":
            print("Thank you for using the calculator!")
            break

        if choice not in {"1", "2", "3", "4"}:
            print("Invalid selection. Please try again.")
            continue

        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")

        try:
            if choice == "1":
                result = add(a, b)

            elif choice == "2":
                result = subtract(a, b)

            elif choice == "3":
                result = multiply(a, b)

            else:
                result = divide(a, b)

            print(f"\nResult: {result:g}")

        except ValueError as error:
            print(f"\nError: {error}")


if __name__ == "__main__":
    main()
