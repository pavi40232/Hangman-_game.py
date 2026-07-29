import random

# Predefined words
words = {
    "PYTHON": "Programming Language",
    "COMPUTER": "Electronic Device",
    "KEYBOARD": "Input Device",
    "INTERNET": "Global Network",
    "MONITOR": "Output Device"
}

# Select random word
word = random.choice(list(words.keys()))
hint = words[word]

guessed_letters = []
wrong_guesses = 0
max_attempts = 6

print("=" * 50)
print("        WELCOME TO HANGMAN GAME")
print("=" * 50)
print("Hint:", hint)

while wrong_guesses < max_attempts:

    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Guessed Letters:", guessed_letters)
    print("Remaining Attempts:", max_attempts - wrong_guesses)

    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").upper()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Correct Guess!")
    else:
        wrong_guesses += 1
        print("❌ Wrong Guess!")

        if wrong_guesses == 1:
            print(" +---+")
            print(" |   |")
            print("     |")
            print("     |")
            print("     |")
            print("=====")

        elif wrong_guesses == 2:
            print(" +---+")
            print(" |   |")
            print(" O   |")
            print("     |")
            print("     |")
            print("=====")

        elif wrong_guesses == 3:
            print(" +---+")
            print(" |   |")
            print(" O   |")
            print(" |   |")
            print("     |")
            print("=====")

        elif wrong_guesses == 4:
            print(" +---+")
            print(" |   |")
            print(" O   |")
            print("/|   |")
            print("     |")
            print("=====")

        elif wrong_guesses == 5:
            print(" +---+")
            print(" |   |")
            print(" O   |")
            print("/|\\  |")
            print("     |")
            print("=====")

        elif wrong_guesses == 6:
            print(" +---+")
            print(" |   |")
            print(" O   |")
            print("/|\\  |")
            print("/ \\  |")
            print("=====")

if wrong_guesses == max_attempts:
    print("\n💀 Game Over!")
    print("The correct word was:", word)

print("\nThank you for playing Hangman!")