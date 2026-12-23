# A simple ATM that checks withdrawal, shows the balance and handles wrong input too
Balance = 1000
while True:
    try:
        withdraw = int(input("Enter ur withdrawal amount:"))
        if withdraw == 0:
            break
        elif withdraw < 0:
            print("Invalid amount")
            continue
        elif withdraw > Balance:
            print("Not enough balance")
            continue
        Balance = Balance - withdraw
        print(Balance)
    except ValueError:
        print("Please Enter a number")
print("Final" ,Balance)