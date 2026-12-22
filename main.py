
import random
from collections import Counter
import string

def number_guessing_game():
    print("\n===== NUMBER GUESSING GAME =====")

    secret_number = random.randint(1, 100)
    attempts = 7

    print("Guess a number between 1 and 100")
    print("You have 7 attempts!")

    for attempt in range(1, attempts + 1):
        try:
            guess = int(input("Enter your guess: "))

            if guess < secret_number:
                print("Too Low! Try Higher.")
            elif guess > secret_number:
                print("Too High! Try Lower.")
            else:
                score = (attempts - attempt + 1) * 10
                print("Congratulations! You Won!")
                print("Your Score:", score)
                return

        except ValueError:
            print("Enter a valid number!")

    print("Game Over!")
    print("Correct Number:", secret_number)


def word_counter():
    print("\n===== WORD COUNTER =====")

    filename = input("Enter file name: ")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()

        words = text.lower().split()

        cleaned_words = [
            word.strip(string.punctuation) for word in words
        ]
        cleaned_words = [w for w in cleaned_words if w]

        frequency = Counter(cleaned_words)

        print("Total Words:", len(cleaned_words))
        print("Total Characters:", len(text))
        print("Unique Words:", len(frequency))

        print("\nWord Frequency:")
        for word, count in frequency.most_common():
            print(word, ":", count)

        if frequency:
            print("Most Used Word:", frequency.most_common(1)[0][0])

    except FileNotFoundError:
        print("File not found!")


def main():
    while True:
        print("\n===== SMARTPLAY TOOL =====")
        print("1. Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            number_guessing_game()
        elif choice == "2":
            word_counter()
        elif choice == "3":
            print("Thank you for playing!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
