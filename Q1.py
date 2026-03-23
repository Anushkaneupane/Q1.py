import random
choices = ["rocks","paper", "Scissors"]
while True:
    user = input("\nEnter rocks, paper, or scissors (or 'exit' to quit):" ).lower()
    if user =="exit":
        print("Game Over!")
        break
    if user not in choices:
        print("Invalid choice!")
        continue
    computer = random.choices (choices)
    print("Computer chose:", computer)

    if user == computer:
        print("It's a tie!")
    elif (user == "rocks" and computer == "Scissors") or (user == "paper" and computer == "rocks") or (user == "scissor" and computer == "paper"):
        print("You win!")
    else:
        print("computer Win!")
