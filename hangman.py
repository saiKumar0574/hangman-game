import random

# List of predefined words
words = ["python", "apple", "orange", "laptop", "computer"]

# Randomly choose a word
word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_wrong = 6

print("=" * 40)
print("      WELCOME TO HANGMAN GAME")
print("=" * 40)

while wrong_guesses < max_wrong:

    # Display the word
    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    # Check if player guessed the word
    if "_" not in display:
        print("\n🎉 Congratulations! You guessed the word:", word)
        break

    # User input
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet.")
        continue

    # Check repeated letter
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check correct or wrong
    if guess in word:
        print("✔ Correct Guess!")
    else:
        wrong_guesses += 1
        print("✘ Wrong Guess!")
        print("Remaining Chances:", max_wrong - wrong_guesses)

# Game Over
if wrong_guesses == max_wrong:
    print("\n❌ Game Over!")
    print("The correct word was:", word)
