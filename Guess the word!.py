'''
Psuedecode:
1. print out the welcome statement and explain to the user
how the game works
2. Ask the user to choose a category until the user enters a
valid category.
3. Choose a random secret word from the given category
4. Set the display word to all underscores
5. Keep asking the user to guess a letter until they win
or lose
6. Check to see if the user asked for a hint, if so take away 2 tries
and give them a random letter in the secret word.
7. After each guess, validate it to make sure it meets
all the requirements
8. If the guess is valid, check to see if the user already guessed
that letter, if so warn the user and reprompt
9. If it is valid and not a repeated guess, add it to the guessed_letters
list
10. Then check to see if the secret word contains the guess letter. If so,
update display word to change the position of the guessed letter from an
underscore to the letter.
11. If the guessed letter is not in the word then the number of tries decreases by 1
12. If the user has yet won or lost the
game. If the user has no tries left, he will be told the game is over and he has lost and
will be asked if he wants to play another round. Also, the number of loses will increase by
1 and the ratio of wins to loses will be displayed.
13. If the display word has no underscores left, that means the user won the game. The user
will be notified and will be asked if he wants to play again. the number of wins will increase by
1 and the ratio of wins to loses will be displayed.
14. If the game has not yet ended, the current status of number of tries left, the current display
word, and the letters guessed so far will be shown after each round.
'''

import random

# === Main Game Loop ===
# Initialize win and lose variables so it can be used later on
print (
      "Welcome! In this game, you will choose a category and will need to try to"
      "guess the word related to that category."
      )
print (
      "You will have 10 tries to try to guess letters and if you figure out the word before your tries"
      " are used up, you win!"
      )
print (
      "If you would like a hint, type 'hint' and it will cost you 2 tries."
      )
win = 0
loss = 0
# Outer loop allows the entire game to restart if the user chooses "play again"
while True:
    # Initialize all game variables at the start of each new round
    category_list = ['animals', 'sports', 'foods']
    word_pool = []
    guessed_letters = []
    display_words = []
    hint_index = 0
    hint_letter = ''
    num_tries = 10
    out = False

    # === Category Selection Loop ===
    # Keeps asking for a valid category until user enters one from the list
    while True:
        category = input("Please choose a category: (animals, sports, foods)").strip().lower()
        if category not in category_list:
            print("Please choose a valid category")
            continue
        else:
            break

    # === Assign word list based on category ===
    # Each category has its own list of possible secret words
    if category == 'animals':
        word_pool = [
                    'zebra', 'monkey', 'tiger',
                    'lion', 'bear', 'wolf', 'gorilla',
                    'mouse', 'deer', 'possum', 'horse',
                    'donkey', 'sheep', 'goat', 'chipmunk',
                    'butterfly', 'elephant', 'rabbit',
                    'hamster', 'snake'
                    ]
        secret_word = random.choice(word_pool).strip()
    elif category == 'sports':
        word_pool = [
                    'soccer', 'football', 'hockey',
                    'dance', 'gymnastics', 'baseball',
                    'cricket', 'swimming', 'basketball',
                    'dodgeball', 'volleyball', 'tennis',
                    'golf', 'boxing', 'surfing', 'wrestling',
                    'handball', 'pingpong', 'karate', 'lacrosse'
                    ]
        secret_word = random.choice(word_pool).strip()
    elif category == 'foods':
        word_pool = [
                    'cake', 'pizza', 'sushi', 'pasta',
                    'waffle', 'chicken', 'hamburger',
                    'salad', 'cereal', 'fish', 'bread',
                    'steak', 'potato', 'yogurt',
                    'soup', 'tacos', 'popcorn', 'eggs',
                    'rice', 'cheese'
                    ]
        secret_word = random.choice(word_pool).strip()

    # Create display version of the word using underscores
    for ch in secret_word:
        display_words.append("_")

    # === Main Guessing Loop ===
    # Handles player guesses, win/loss checks, and restarting logic
    while True:
        guess = input("Guess a letter: ").strip().lower()

        # Input validation for blank, non-letter, or multi-character guesses
        if guess == '':
            print("Invalid guess, cannot be blank")
            continue
        # If user asks for a hint, program will generate a random letter in
        # secret word to be displayed to user and it will cost 2 tries.
        elif guess == 'hint':
            hint_index = random.randint(0, len(secret_word) - 1)
            hint_letter = secret_word[hint_index]
            display_words[hint_index] = hint_letter
            num_tries -= 2
            print(
                f"Random Letter:{hint_letter}"
                f"Word:{display_words} "
                f"Tries:{num_tries}"
                 )
        elif not guess.isalpha():
            print("Invalid guess, must be a letter")
            continue
        elif len(guess) != 1:
            print("Invalid guess, must only be one character")
        else:
            # Check for repeated guesses
            if guess in guessed_letters:
                print("You already guessed that letter")
                continue

            # Store the guessed letter
            guessed_letters.append(guess)

            # Check if guess is in secret word and update display
            for i in range(len(secret_word)):
                if guess == secret_word[i]:
                    display_words[i] = guess

            # Deduct tries for incorrect guess
            if guess not in secret_word:
                num_tries -= 1

            # === Losing Condition ===
            if num_tries == 0:
                loss += 1
                print(f"Sorry you lost the game, word was {secret_word}")
                print(f" Score: {win} wins and {loss} losses")
                play_again = input("Would you like to play again? (y/n): ").lower()

                # Handle invalid replay input
                if play_again not in ('y', 'n'):
                    print("Cannot be blank, can either be 'y' or 'n'")
                elif play_again == 'n':
                    print("Thank you for playing")
                    exit()  # ends program completely
                elif play_again == 'y':
                    print("Restarting game...\n")
                    break  # exits current round, restarts outer loop

            # Checks if the player wins and if the complete word is guessed
            is_over = True
            for i in range(len(display_words)):
                if display_words[i] == "_":
                    is_over = False
            # If player wins, he will be told and asked if he wants to play again
            if is_over:
                win += 1
                print("You guessed the word! You win!")
                print(f" Score: {win} wins and {loss} losses")
                play_again = input("Do you want to play again? (y/n): ").lower()


                # Handle invalid replay input
                if play_again not in ['y', 'n']:
                    print("Must be 'y' or 'n'")
                elif play_again == 'n':
                    print("Thank you for playing")
                    exit()  # ends program
                else:
                    print("New Round starting now\n")
                    break  # restarts game (outer loop continues)

            # Show progress: current guessed letters, tries left, and display
            print(
                 f" Word: {display_words} "
                 f"Tries Left: {num_tries} "
                 f"Letters Guessed: {sorted(guessed_letters)}"
                 )
