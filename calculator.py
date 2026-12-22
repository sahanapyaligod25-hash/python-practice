# A simple calculator using a while loop and try/except to handle wrong input
while True:
    try:
        num1 = input("Enter ur first number:")
        if num1 == "q":
         break
        num1 = int(num1)
        op = input("Enter ur operator:")
        num2 = int(input("Enter ur second number:"))
        if op == "+":
            print(num1 + num2)
        elif op == "-":
            print(num1 - num2)
        elif op == "*":
            print(num1 * num2)
        elif op == "/":
            print(num1 / num2)
        else:
            print("sorry wrong op")
    except ZeroDivisionError:
        print("0 can't div")
    except ValueError:
        print("Please enter number")
