import os


operations = {
    "1": "Addition (+)",
    "2": "Subtraction (-)",
    "3": "Multiplication (*)",
    "4": "Division (/)",
    "5": "Power (**)",
    "6": "Modulus (%)",
    "0": "Exit"
}


# Display calculator menu
def show_menu():
    print("\n========== CALCULATOR ==========")

    for key, value in operations.items():
        print(f"{key}. {value}")

    print("================================")


# Get two numbers from user
def get_numbers():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    return a, b


# Main program
while True:

    show_menu()

    operation = input("Select an operation: ")

    match operation:

        case "1":
            a, b = get_numbers()
            print("\nResult:", a + b)

        case "2":
            a, b = get_numbers()
            print("\nResult:", a - b)

        case "3":
            a, b = get_numbers()
            print("\nResult:", a * b)

        case "4":
            a, b = get_numbers()

            if b != 0:
                print("\nResult:", a / b)
            else:
                print("\nError: Division by zero!")

        case "5":
            a, b = get_numbers()
            print("\nResult:", a ** b)

        case "6":
            a, b = get_numbers()

            if b != 0:
                print("\nResult:", a % b)
            else:
                print("\nError: Modulus by zero!")

        case "0":
            print("\nCalculator closed. Goodbye!")
            break

        case _:
            print("\nInvalid operation!")

    input("\nPress Enter to perform a new calculation...")

    os.system("cls")