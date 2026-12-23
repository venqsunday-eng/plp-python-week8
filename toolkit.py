"""Personal Mini-Toolkit: a menu of small, useful Python tools."""


def grade_checker():
    # Tool 1: Convert a score into a grade using conditional statements.
    print("\n--- Grade Checker ---")
    try:
        score = float(input("Enter your score (0-100): "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if score < 0 or score > 100:
        print("Score must be between 0 and 100.")
    elif score >= 80:
        grade = "A"
    elif score >= 70:
        grade = "B"
    elif score >= 60:
        grade = "C"
    elif score >= 50:
        grade = "D"
    else:
        grade = "E"

    if 0 <= score <= 100:
        print(f"Your score is {score:g}. Your grade is {grade}.")


def number_analyzer():
    # Tool 2: Collect numbers in a loop and analyze the values.
    print("\n--- Number Analyzer ---")
    try:
        count = int(input("How many numbers do you want to analyze? "))
        if count <= 0:
            print("Please enter a number greater than zero.")
            return
    except ValueError:
        print("Please enter a whole number.")
        return

    numbers = []
    for index in range(count):
        while True:
            try:
                value = float(input(f"Enter number {index + 1}: "))
                numbers.append(value)
                break
            except ValueError:
                print("That was not a valid number. Try again.")

    total = sum(numbers)
    average = total / len(numbers)
    print(f"Numbers entered: {numbers}")
    print(f"Total: {total:g}")
    print(f"Average: {average:g}")
    print(f"Largest: {max(numbers):g}")
    print(f"Smallest: {min(numbers):g}")


def shopping_list():
    # Tool 3: Change a mutable list by adding, viewing, and removing items.
    items = []
    print("\n--- Shopping List ---")

    while True:
        print("\n1. Add an item")
        print("2. View list")
        print("3. Remove an item")
        print("4. Return to main menu")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            item = input("Enter item name: ").strip()
            if item:
                items.append(item)
                print(f"Added: {item}")
            else:
                print("Item name cannot be empty.")
        elif choice == "2":
            if not items:
                print("Your shopping list is empty.")
            else:
                print("\nYour shopping list:")
                for number, item in enumerate(items, start=1):
                    print(f"{number}. {item}")
        elif choice == "3":
            if not items:
                print("There are no items to remove.")
                continue
            for number, item in enumerate(items, start=1):
                print(f"{number}. {item}")
            try:
                item_number = int(input("Enter the item number to remove: "))
                if 1 <= item_number <= len(items):
                    removed = items.pop(item_number - 1)
                    print(f"Removed: {removed}")
                else:
                    print("That item number is not on the list.")
            except ValueError:
                print("Please enter a whole number.")
        elif choice == "4":
            print("Returning to the main menu.")
            break
        else:
            print("Invalid choice. Select 1, 2, 3, or 4.")


def mini_calculator():
    # Tool 4: Perform basic calculations and prevent division by zero.
    print("\n--- Mini Calculator ---")
    try:
        first = float(input("Enter the first number: "))
        second = float(input("Enter the second number: "))
    except ValueError:
        print("Please enter valid numbers.")
        return

    print("Choose an operation: +  -  *  /")
    operation = input("Operation: ").strip()

    if operation == "+":
        answer = first + second
    elif operation == "-":
        answer = first - second
    elif operation == "*":
        answer = first * second
    elif operation == "/":
        if second == 0:
            print("You cannot divide by zero.")
            return
        answer = first / second
    else:
        print("Unknown operation. Choose +, -, *, or /.")
        return

    print(f"Result: {first:g} {operation} {second:g} = {answer:g}")


def show_menu():
    print("\n========== PERSONAL MINI-TOOLKIT ==========")
    print("1. Grade Checker")
    print("2. Number Analyzer")
    print("3. Shopping List")
    print("4. Mini Calculator")
    print("5. Quit")
    print("===========================================")


def main():
    print("Welcome to your Personal Mini-Toolkit!")

    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            grade_checker()
        elif choice == "2":
            number_analyzer()
        elif choice == "3":
            shopping_list()
        elif choice == "4":
            mini_calculator()
        elif choice == "5":
            print("\nThank you for using the Personal Mini-Toolkit. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
