
x = float(input("Enter first number: "))
o = input("Enter operator: ")  # +, -, *, /, %, **, ^
y = float(input("Enter second number: "))

if o == "+":
    print(x + y)

elif o == "-":
    print(x - y)

elif o == "*":
    print(x * y)

elif o == "/":
    print(x / y)

elif o == "%":
    print(x % y)

elif o == "**" or o == "^": # or o == "^" for convenience
    print(x ** y)

else:

    print("Invalid operator")

