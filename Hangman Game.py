import random

# List of predefined words
words = ["apple", "banana", "cherry", "orange", "grape"]

# Select a random word
word_to_guess = random.choice(words)
guessed_letters = []
attempts_left = 6

print("Welcome to Hangman!")
print("_ " * len(word_to_guess))

# Game loop
while attempts_left > 0:
    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word_to_guess:
        print("Good guess!")
    else:
        print("Wrong guess!")
        attempts_left -= 1

    # Display current progress
    display_word = ""
    for letter in word_to_guess:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print(display_word)

    # Check if player has won
    if "_" not in display_word:
        print("Congratulations! You guessed the word:", word_to_guess)
        break

else:
    print("Sorry, you ran out of attempts. The word was:", word_to_guess)
