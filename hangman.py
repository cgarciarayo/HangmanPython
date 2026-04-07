import csv
import random


class Hangman:
    def __init__(self):
        self.words = []
        self.max_errors = 6
        self.hangman_states = [
            """
------------
|          |
|
|
|
-----
""",
            """
------------
|          |
|          O
|
|
-----
""",
            """
------------
|          |
|          O
|          |
|
-----
""",
            """
------------
|          |
|          O
|         /|
|
-----
""",
            """
------------
|          |
|          O
|         /|\\
|
-----
""",
            """
------------
|          |
|          O
|         /|\\
|         /
-----
""",
            """
------------
|          |
|          O
|         /|\\
|         / \\
-----
"""
        ]

    def load(self, filename):
        """Cargo las palabras desde un fichero CSV."""
        try:
            with open(filename, mode="r", encoding="utf-8") as file:
                reader = csv.reader(file)
                self.words = []

                for row in reader:
                    if row:
                        word = row[0].strip().lower()
                        if word:
                            self.words.append(word)

        except FileNotFoundError:
            print("No se ha encontrado el fichero de palabras.")
            self.words = []

    def get_number_of_words(self):
        """Compruebo cuántas palabras hay disponibles para jugar."""
        total_words = len(self.words)

        if total_words == 30:
            print("Palabras listas, ¡adelante!")
            return True

        print("Vaya, parece que no encontramos todas las palabras necesarias, no podemos dar comienzo al juego.")
        return False

    def choose_word(self, used_words):
        """Elijo una palabra aleatoria que no se haya usado todavía."""
        available_words = [word for word in self.words if word not in used_words]
        return random.choice(available_words)

    def show_word_progress(self, secret_word, guessed_letters):
        """Muestro la palabra con letras acertadas y guiones bajos en las no descubiertas."""
        progress = []

        for letter in secret_word:
            if letter in guessed_letters:
                progress.append(letter.upper())
            else:
                progress.append("_")

        return " ".join(progress)

    def play_round(self, username, round_number, used_words):
        """Juego una ronda completa del ahorcado."""
        secret_word = self.choose_word(used_words)
        used_words.append(secret_word)

        guessed_letters = []
        wrong_letters = []
        errors = 0

        print(f"\n===== RONDA {round_number} =====")
        print(f"Jugador: {username}")

        while errors < self.max_errors:
            print(self.hangman_states[errors])
            print("Palabra:", self.show_word_progress(secret_word, guessed_letters))

            if wrong_letters:
                print("Letras falladas:", ", ".join(wrong_letters).upper())

            user_letter = input("Introduce una letra: ").strip().lower()

            if len(user_letter) != 1 or not user_letter.isalpha():
                print("Debes introducir solo una letra.")
                continue

            if user_letter in guessed_letters or user_letter in wrong_letters:
                print("Esa letra ya la habias probado.")
                continue

            if user_letter in secret_word:
                guessed_letters.append(user_letter)
                print("¡Acierto!")

                if all(letter in guessed_letters for letter in secret_word):
                    print(self.hangman_states[errors])
                    print("Palabra:", self.show_word_progress(secret_word, guessed_letters))
                    print("¡Has acertado la palabra!")
                    return {
                        "word": secret_word,
                        "user_trys": errors,
                        "victory": True,
                        "score": 1
                    }
            else:
                wrong_letters.append(user_letter)
                errors += 1
                print("Fallo.")

        print(self.hangman_states[errors])
        print(f"No has acertado. La palabra era: {secret_word.upper()}")

        return {
            "word": secret_word,
            "user_trys": errors,
            "victory": False,
            "score": 0
        }

    def play_game(self):
        """Ejecuto una partida completa de 3 rondas."""
        username = input("Introduce tu nombre de usuario: ").strip()

        while not username:
            username = input("El nombre de usuario no puede estar vacio. Introducelo de nuevo: ").strip()

        used_words = []
        round_results = []
        final_score = 0

        for round_number in range(1, 4):
            result = self.play_round(username, round_number, used_words)
            round_results.append(result)
            final_score += result["score"]

        print("\n===== FIN DE LA PARTIDA =====")
        print(f"Jugador: {username}")
        print(f"Puntuacion final: {final_score}")

        return username, round_results, final_score