import random
import words_file
import hangman_stages


def play_game():

    print("Welcome to Hangman Game!")
    print("You have 6 lives. Save the game!\n")

    chosen_word = random.choice(words_file.words)

    display = ["_"] * len(chosen_word)
    guessed_letters = []
    lives = 6

    while True:

        print("Word:", " ".join(display))
        print("Lives remaining:", lives)
        print(hangman_stages.stages[lives])

        # Win condition
        if "_" not in display:
            print("🎉 Congratulations! You Won!")
            print("The word was:", chosen_word)
            break

        # Lose condition
        if lives == 0:
            print("💀 Game Over!")
            print("The word was:", chosen_word)
            break

        guess = input("Guess a letter: ").lower()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only ONE valid letter.\n")
            continue

        # Prevent duplicate guess
        if guess in guessed_letters:
            print("You already guessed that letter!\n")
            continue

        guessed_letters.append(guess)

        # Correct guess
        if guess in chosen_word:
            for position in range(len(chosen_word)):
                if chosen_word[position] == guess:
                    display[position] = guess
            print("Correct!\n")

        # Wrong guess
        else:
            lives -= 1
            print("Wrong guess!\n")


if __name__ == "__main__":
    play_game()