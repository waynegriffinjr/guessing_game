# Number guessing game where the user will have 7 attemps to guess the correct number

import random

play_again = "yes"

while play_again.lower() in ["yes", "y"]:

    ark = random.randint(0,100)
    guesses = 0
    max_guesses = 7

    print("=" * 45)
    print(f"I'm thinking of a number between 0 and 100.")
    print(f"You will have {max_guesses} total chances to win the game.")

    while guesses < max_guesses:
        try:
            entry = int(input(f"--Attempt {guesses + 1}/{max_guesses}: "))
        except ValueError:
            print("Please enter a valid whole number. ")
            continue
        
        guesses += 1
        
        if entry == ark:
            print(f"\nYou won in {guesses} attempts!")
            break
        elif entry < ark:
            print("Too Low!")
        else:
            print("Too High!")
            
        remaining_guesses = max_guesses - guesses
        if remaining_guesses > 0:
            print(f"{remaining_guesses} attempts remaining. Choose carefully!" )
            
        else: print(f"\nGAME OVER!!! The secret number was {ark}")
            
    play_again = input("\nWould you like to play again? (yes/no): ")
    
print("Thanks for playing. Try again soon!")

            

            
            
            
        