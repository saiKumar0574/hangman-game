import random

# Predefined words
words = ["python", "computer", "program", "hangman", "developer"]

# Select a random word
word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_wrong = 6

print("=" * 40)
print("        HANGMAN GAME")
print("=" * 40)

while wrong_guesses < max_wrong:

    # Display current progress
    display = ""
    completed = True

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
            completed = False

    print("\nWord:", display)
    print("Wrong guesses left:", max_wrong - wrong_guesses)
    print("Guessed letters:", " ".join(guessed_letters))

    if completed:
        print("\n🎉 Congratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    # Validation
    if len(guess) != 1 or not guess.isalpha():
        print("Enter only one alphabet.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Correct!")
    else:
        wrong_guesses += 1
        print("❌ Wrong!")

else:
    print("\n💀 Game Over!")
    print("The word was:", word)
