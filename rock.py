import random

def play_game():
    # Define possible choices
    choices = ["rock", "paper", "scissors"]

    play = True
    while play:
        print("THE COMPUTER HAS SELECTED BETWEEN ROCK, PAPER AND SCISSORS. GUESS WHAT THE COMPUTER SELECTED")

        # Get user choice
        user_choice = input("Enter your choice (rock, paper, scissors or 'quit' to exit): ").lower()
        if user_choice == "quit":
            print("Thanks for playing! Goodbye.")
            play = False
            break
        if user_choice not in choices:
            print("Invalid choice. Please select rock, paper, or scissors.")
            continue

        # Generate computer choice
        computer_choice = random.choice(choices)
        print(f"Computer chose: {computer_choice}")

        # Determine the winner
        if user_choice == computer_choice:
            print("You got it!")
            play= False
        else:
            print('x'*50)
            print("Not quite. You can try again")

# Run the game
play_game()
