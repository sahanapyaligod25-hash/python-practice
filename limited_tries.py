# Guess-the-number game with 3 chances
magical_num = 7
chances = 3
while True:
    num = int(input("Enter ur num:"))
    if magical_num == num:
        print("That's correct")
        break
    else:
        chances = chances - 1
        if chances == 0: 
            print("Game over, the number was", magical_num)
            break
        else:
            print("Nahh guess again")