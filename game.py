"""Country Guessing Game - Main game loop and user interface.

This module implements the main game loop where players guess countries
and receive distance/direction feedback. Players have 6 attempts to guess
the randomly selected country. After correct guesses, a bonus capital
guessing round is offered.

moduleauthor: Jonas Apneseth
"""
import solver as sv
import random

# Welcome message, outside of game loop to show only once
print(
"""
Hello, Welcome to the Country Guessing Game!
Try to guess the randomly selected country within 6 attempts.
the game will provide you with the distance and direction from your guess to the correct country.

Difficulty levels:
- Easy: Top 50 most populous countries
- Medium: Top 120 most populous countries
- Hard: All UN countries

you can type 'list' to see all countries in the selected difficulty level.
Type 'quit' or 'exit' to leave the game at any time.

Good luck!
"""
)

def game():
    """Play one round of the Country Guessing Game.
    
    Prompts the player to select a difficulty level, then runs a single
    game where the player has 6 attempts to guess a randomly selected
    country. For each wrong guess, the player receives the distance and
    direction to the correct country. After a correct guess, offers a
    bonus capital-naming round.
    
    Args:
        None
    
    Returns:
        True if the player guessed the country correctly (won the round).
        False if the player ran out of guesses (lost the round).
        None if the player typed 'quit' or 'exit' to exit the game.
    """
    difficulty_file = sv.select_difficulty()
    countries_df = sv.countries_df(difficulty_file)

    random_id = random.choice(list(countries_df.keys()))
    name_of_random_country = countries_df[random_id][0]

    max_guesses = 6
    guesses = 0

    while guesses < max_guesses:
        user_input = input(f"Please guess a country ({max_guesses - guesses} guesses left): ").strip()
        if user_input.lower() == "list":
            print("Countries in this difficulty level:")
            print(sv.list_countries_matrix(countries_df))
            continue
        
        if user_input.lower() == "quit" or user_input.lower() == "exit":
            print("Thanks for playing! Goodbye!")
            return None
        
        guessed_id = sv.valid_guess_id(user_input, countries_df)
       
        if guessed_id is None:
            print("Invalid country name OR country is not included on this difficulty level." \
            "\nYou can type 'list' to see all countries in the selected difficulty level." \
            "\nPlease try again.")
            continue

        guesses += 1

        if guessed_id == random_id:
            plural = "guesses" if guesses > 1 else "guess"
            print(f"Correct! The country was {name_of_random_country}. You got it in {guesses} {plural}.")
            
            # Bonus: capital guess
            capital_guess = input(f"Bonus round! Can you name the capital of {name_of_random_country}? (english name) ")
            if sv.validate_capital_guess(random_id, capital_guess, countries_df):
                actual_capital = sv.get_capital(random_id, countries_df)
                print(f"Amazing! {actual_capital} is correct!")
            else:
                actual_capital = sv.get_capital(random_id, countries_df)
                if actual_capital:
                    print(f"Nice try! The capital is {actual_capital}.")
            return True

        # show distance and direction
        dist = sv.distance_to_answer(countries_df, random_id, guessed_id)
        direction = sv.direction_to_answer(countries_df, guessed_id, random_id)
        name_of_guessed_country = countries_df[guessed_id][0]
        print(f"The correct Country is {dist:.1f} KM {direction} of {name_of_guessed_country}.")
        

    print(f"You have run out of guesses. The country was {name_of_random_country}. Better luck next time.")
    return False

if __name__ == "__main__":
    while True:
        result = game()
        # If user chose to quit (None), exit the game loop
        # If user won (True) or lost (False), offer to play again
        if result is None:
            break
        again = input("Play again? (y/n): ").lower()
        if again != "y" and again != "yes":
            print("Thanks for playing! Goodbye!")
            break
