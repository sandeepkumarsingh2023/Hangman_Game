import random

WORDS = ["python", "computer", "college", "student", "program"]

def play_game():
    word = random.choice(WORDS)
    guessed = []
    attempts = 6
    print("\n=== HANGMAN GAME ===")

    while attempts > 0:
        shown = " ".join(letter if letter in guessed else "_" for letter in word)
        print("\nWord:", shown, "| Incorrect guesses left:", attempts)

        if all(letter in guessed for letter in word):
            print("You won! The word was:", word)
            return

        guess = input("Enter one letter: ").lower().strip()
        if not guess:
            print("Blank input is not allowed.")
            continue
        if len(guess) != 1 or not guess.isalpha():
            print("Enter exactly one alphabetic letter.")
            continue
        if guess in guessed:
            print("You already guessed that letter.")
            continue

        guessed.append(guess)
        if guess in word:
            print("Correct!")
        else:
            attempts -= 1
            print("Wrong!")

    print("Game over! The word was:", word)

def main():
    while True:
        play_game()
        if input("Play again? (yes/no): ").lower().strip() not in ("yes", "y"):
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()
