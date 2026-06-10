import random

words = ["python", "apple", "guitar", "school", "banana"]
word = random.choice(words)

guessed_word = ["_"] * len(word)
guessed_letters = []
attempts_left = 6

print("=== Welcome to Hangman ===")

while attempts_left > 0 and "_" in guessed_word:
    print("\nWord:", " ".join(guessed_word))
    print("Attempts left:", attempts_left)

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter a single letter only.")
        continue

    if guess in guessed_letters:
        print("Already guessed!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
        print("Correct!")
    else:
        attempts_left -= 1
        print("Wrong!")

if "_" not in guessed_word:
    print("You won! Word =", word)
else:
    print("Game Over! Word =", word)