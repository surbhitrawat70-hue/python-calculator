import math

print("=========== Python Calculator============")

while True:
    print("\nOperation")
    print("+ Addition")
    print("- Subtraction")
    print("* Multiplication")
    print("/ Division")
    print("^ Power")
    print("sqrt Square Root")
    print("exit Quit Calculator")

    option = input("\n Choose an operation")

    if option == "exit":
        print("Calculator close!!")
        break

    if option == "sqrt":
        n = float(input("Enter number = "))
        print("Result =", math.sqrt(n))
        continue

    num1 = float(input("Enter your first number = "))
    num2 = float(input("Enter your second number = "))

    if option == "+":
        print("Result =", num1 + num2)

    elif option == "-":
        print("Result =", num1-num2)

    elif option == "/":
        if num2 != 0:
            print("Result =", num1/num2)
        
        else:
            print("Error! Cannot divided by zero")

    elif option == "^":
        print("Reault =", num1**num2)

    else:
        print("Invalid operation!")