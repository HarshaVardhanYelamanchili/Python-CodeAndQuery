print("--- Calculator ---")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = input("Enter your choice (1-4): ")

if choice == "1" or choice == "2" or choice == "3" or choice == "4":
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice == "1":
        print("Result:", a + b)
    elif choice == "2":
        print("Result:", a - b)
    elif choice == "3":
        print("Result:", a * b)
    elif b == 0:
        print("Error: Cannot divide by zero.")
    else:
        print("Result:", a / b)
else:
    print("Invalid choice")