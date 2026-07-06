import random

print("Rock Paper Scissors Game")

choices = ["rock", "paper", "scissors"]
while True:
    u = input("Choose rock, paper, or scissors: ").lower()

    if u not in choices:
        print("Invalid input! Please choose rock, paper, or scissors.")
        u = input("Choose rock, paper, or scissors: ").lower()
    else:
        c = random.choice(choices)

    print("You chose:", u)
    print("Computer chose:", c)

    if u == c:
        print("It's a tie!")

    elif (u == "rock" and c == "scissors") or \
         (u == "paper" and c == "rock") or \
         (u == "scissors" and c == "paper"):
        print("You win!")

    else:
        print("Computer wins!")