# Divides two numbers and handles word input and divide by zero
try:
   first= int(input("Enter ur first num:"))
   second = int(input("enter ur second num:"))
   Division = (first/second)
   print(Division)
except ValueError:
    print("This is  not num")
except ZeroDivisionError:
    print("Please enter ur second num properly")