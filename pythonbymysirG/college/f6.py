def calculator():
    print("Simple Calculator")
    print("-----------------")
    print("Select operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    # Get user's choice
    choice = input("Enter choice (1/2/3/4): ")
    if choice not in ('1', '2', '3', '4'):
        print("Invalid choice. Please run again and choose 1, 2, 3 or 4.")
        return

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("That doesn't look like a number. Please run again.")
        return

    if choice == '1':
        result = num1 + num2
        op = '+'
    elif choice == '2':
        result = num1 - num2
        op = '-'
    elif choice == '3':
        result = num1 * num2
        op = '*'
    else:  # choice == '4'
        if num2 == 0:
            print("Error: Division by zero is undefined.")
            return
        result = num1 / num2
        op = '/'

    print(f"{num1} {op} {num2} = {result}")

if __name__ == "__main__":
    calculator()
