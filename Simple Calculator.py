# Simple Calculator:

num1 = float(input("Enter number a: "))
num2 = float(input("Enter number b: "))
operator = input("""choose your operation:
                   +  for addition,
                   -  for subtraction,
                   *  for multiplication,
                   /  for division.
                 """ )

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 == 0:
        print (f"invalid oparetion, division by zero is not allowed")
    else:
        result = num1 / num2
else:
    print (f"invalid oparetor")

print (f"result = {result}")