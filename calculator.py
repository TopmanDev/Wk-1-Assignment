# Assignment

# Ask the user to input two numbers
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Ask the user to input the operation
operation = input("Enter operation (+, -, *, /, %): ")

# Perform the calculation based on the operation
if operation == "+":
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")
elif operation == "-":
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")
elif operation == "*":
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")
    else:
        print("Error: Division by zero is not allowed.")
elif operation == "%":
    if num2 != 0:
        percentage = (num1 / num2) * 100
        print(f"{num1} is {percentage:.2f}% of {num2}")
    else:
        print("Error: Cannot calculate percentage with a denominator of zero.")
else:
    print("Invalid operation. Please enter +, -, *, / or %.")
