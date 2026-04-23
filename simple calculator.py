# Simple Calculator Program# Introduction
print("Welcome to the Simple Calculator!")
print("You can perform the following operations:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

# Instructions
print("\nInstructions:")
print("Enter two numbers and choose an operation from the list above.\n")

# Taking input from the user
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
operation = input("Enter the operation (+, -, *, /): ")

# Conditional statements to perform calculations
if operation == "+":
    result = num1 + num2
    print(f"The result of {num1} + {num2} is {result}")

elif operation == "-":
    result = num1 - num2
    print(f"The result of {num1} - {num2} is {result}")

elif operation == "*":
    result = num1 * num2
    print(f"The result of {num1} * {num2} is {result}")

elif operation == "/":
    if num2 != 0:
        result = num1 / num2
        print(f"The result of {num1} / {num2} is {result}")
    else:
        print("Error: Division by zero is not allowed.")

else:
    print("Invalid operation. Please choose from +, -, *, /.")