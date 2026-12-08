def calculator(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        return a / b
    elif operator == "%":
        return a % b
    else:
        return "Invalid operator"


num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

op = input("Enter operator (+, -, *, /, %): ")

result = calculator(num1, num2, op)

print("Result:", result)