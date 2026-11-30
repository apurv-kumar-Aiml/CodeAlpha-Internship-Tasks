import random

# List of 5 predefined words
words = ["python", "computer", "program", "internet", "science"]

# Randomly select a word
secret_word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Maximum incorrect attempts
attempts = 6

print("================================")
print("       WELCOME TO HANGMAN")
print("================================")

# Game loop
while attempts > 0:

    # Display current word progress
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Remaining Attempts:", attempts)

    # Check if player has guessed the complete word
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You WON!")
        break

    # Take input from player
    guess = input("Guess a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet!")
        continue

    # Check repeated guesses
    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    # Check correct or incorrect guess
    if guess in secret_word:
        print("Correct Guess!")
    else:
        attempts -= 1
        print("Wrong Guess!")

# Check losing condition
if attempts == 0:
    print("\nGame Over! You LOST!")
    print("The correct word was:", secret_word)

print("\nThanks for Playing Hangman!")