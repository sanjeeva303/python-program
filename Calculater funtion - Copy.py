def calculator(a, b, operator):
    
    # Checking operator and performing operation
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        return a / b
    else:
        return "Invalid Operator"

# Taking input from user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")

# Calling the function and displaying result
result = calculator(num1, num2, op)
print("Result:", result)