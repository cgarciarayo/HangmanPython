from hangman import Hangman


def main():
    game = Hangman()
    game.load("words.csv")

    if game.get_number_of_words():
        game.play_game()


if __name__ == "__main__":
    main()