import random
STAGES = [
    """
  +---+
  |   |
      |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========""",
]
def get_word_from_user():
    """Ask a second player (or the user themselves) to enter a secret word."""
    print("\n" + "=" * 30)
    print("       WORD SETUP")
    print("=" * 30)
    while True:
        word = input("Enter the secret word (letters only): ").strip().lower()
        if not word.isalpha():
            print("  Only letters allowed, no spaces or numbers.")
        elif len(word) < 2:
            print("  Word must be at least 2 letters.")
        else:
            print("\n" * 40)
            return word
def display_board(wrong_guesses, guessed_letters, word):
    print(STAGES[len(wrong_guesses)])
    print("\nWord: ", end="")
    print(" ".join(ch if ch in guessed_letters else "_" for ch in word))
    if wrong_guesses:
        print(f"\nWrong guesses ({len(wrong_guesses)}/6): {', '.join(sorted(wrong_guesses))}")
    print()
def get_guess(guessed_letters):
    while True:
        guess = input("Guess a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("  Please enter a single letter.")
        elif guess in guessed_letters:
            print("  You already guessed that letter.")
        else:
            return guess
def play():
    print("\n" + "=" * 30)
    print("       HANGMAN GAME")
    print("=" * 30)
    print("\nHow should the word be chosen?")
    print("  1. I will enter a word")
    print("  2. Pick a random word")
    choice = input("Enter 1 or 2: ").strip()
    if choice == "1":
        word = get_word_from_user()
    else:
        WORDS = ["python", "hangman", "keyboard", "random", "galaxy"]
        word = random.choice(WORDS)
        print(f"\nA random word has been chosen ({len(word)} letters). Good luck!\n")
    guessed_letters = set()
    wrong_guesses   = []
    print(f"The word has {len(word)} letter(s). Let's play!\n")
    while True:
        display_board(wrong_guesses, guessed_letters, word)
        if all(ch in guessed_letters for ch in word):
            print(f"🎉  You won! The word was '{word}'.")
            break
        if len(wrong_guesses) >= 6:
            print(STAGES[6])
            print(f"💀  Game over! The word was '{word}'.")
            break
        guess = get_guess(guessed_letters)
        guessed_letters.add(guess)
        if guess in word:
            print(f"  ✔  '{guess}' is in the word!")
        else:
            wrong_guesses.append(guess)
            remaining = 6 - len(wrong_guesses)
            print(f"  ✘  '{guess}' is not in the word. {remaining} guess(es) left.")
    print()
    again = input("Play again? (y/n): ").strip().lower()
    if again == "y":
        play()
    else:
        print("Thanks for playing! Bye 👋")

if __name__ == "__main__":
    play()
