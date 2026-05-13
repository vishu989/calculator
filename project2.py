# Simple Calculator Project

while True:
    print("\n===== SIMPLE CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    # Exit condition
    if choice == 5:
        print("Calculator Closed")
        break

    # Input numbers
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    # Operations
    if choice == 1:
        result = num1 + num2
        print("Addition =", result)

    elif choice == 2:
        result = num1 - num2
        print("Subtraction =", result)

    elif choice == 3:
        result = num1 * num2
        print("Multiplication =", result)

    elif choice == 4:
        if num2 != 0:
            result = num1 / num2
            print("Division =", result)
        else:
            print("Cannot divide by zero")

    else:
        print("Invalid Choice")
