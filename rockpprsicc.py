import random

def play_game():
    choices = ["rock", "paper", "scissors"]
    
    while True:
        # User choice
        user = input("Choose (rock/paper/scissors): ").lower()
        if user not in choices:
            print("Invalid choice")
            continue
        
        # Computer choice
        computer = random.choice(choices)
        
        # Display choices
        print(f"You: {user}")
        print(f"Computer: {computer}")
        
        # Determine winner
        if user == computer:
            print("Tie!")
        elif (user == "rock" and computer == "scissors") or \
             (user == "paper" and computer == "rock") or \
             (user == "scissors" and computer == "paper"):
            print("You win!")
        else:
            print("Computer wins!")
        
        # Play again?
        again = input("\nPlay again? (y/n): ").lower()
        if again != 'y':
            break

if __name__ == "__main__":
    print("Rock Paper Scissors")
    print("-" * 20)
    play_game()
