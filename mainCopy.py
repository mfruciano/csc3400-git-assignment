from calculator import add, subtract, multiply, divide, power, square_root

print("Calculator")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. Power")
print("6. Square Root")

choice = input("Enter your choice: ")

if choice == "1":
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Result:", add(a, b))

elif choice == "2":
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Result:", subtract(a, b))

elif choice == "3":
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Result:", multiply(a, b))

elif choice == "4":
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Result:", divide(a, b))

elif choice == "5":
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Result:", power(a, b))

elif choice == "6":
    a = float(input("Enter a number: "))
    print("Result:", square_root(a))

else:
    print("Invalid choice")