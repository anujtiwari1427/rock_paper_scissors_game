import random

#choice 
choices = ["rock", "paper", "scissors"]

print(" Welcome to Rock-Scissors-Papers Games!")
print(" Type 'rock', 'paper', or 'scissors' to play. ")
print("Type 'exit' to quit the game. \n")

while True:
    user = input(" Your choice : ").lower()

    if user == "exit":
        print(" Thanks for playing! Goodbye! ")
        break
    if user not in choices:
        print("Invalid choice! Please choose rock, paper and scissors. \n")
        continue
    
    computer = random.choice(choices)
    print(f" computer chose: {computer}")

    if user == computer:
        print(" It's a title \n")
        
    elif (user == "rock" and computer == "scissors") or \
         (user == "scissors" and computer == "paper") or \
         (user == "paper" and computer == "rock"):
        print(" You win!\n")
    else:
        print(" You lose!\n")
        