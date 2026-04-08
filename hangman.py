import csv
import random
from uuid import uuid4
from datetime import datetime


class Hangman:
    def __init__(self):
        self.words = []
        self.max_errors = 6
        self.hangman_states = [
            """
   +---+
   |   |
       |
       |
       |
       |
 =========
""",
            """
   +---+
   |   |
   O   |
       |
       |
       |
 =========
""",
            """
   +---+
   |   |
   O   |
   |   |
       |
       |
 =========
""",
            """
   +---+
   |   |
   O   |
  /|   |
       |
       |
 =========
""",
            """
   +---+
   |   |
   O   |
  /|\\  |
       |
       |
 =========
""",
            """
   +---+
   |   |
   O   |
  /|\\  |
  /    |
       |
 =========
""",
            """
   +---+
   |   |
   O   |
  /|\\  |
  / \\  |
       |
 =========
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

        print("\n" + "=" * 55)
        print("           COMPROBACION DE PALABRAS")
        print("=" * 55)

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

    def show_round_header(self, username, round_number):
        """Muestro la cabecera visual de la ronda."""
        print("\n" + "=" * 55)
        print(f"                    RONDA {round_number}")
        print("=" * 55)
        print(f"Jugador: {username}")

    def show_status(self, secret_word, guessed_letters, wrong_letters, errors):
        """Muestro el estado actual de la ronda."""
        print(self.hangman_states[errors])
        print(f"Palabra: {self.show_word_progress(secret_word, guessed_letters)}")
        print(f"Intentos restantes: {self.max_errors - errors}")

        if wrong_letters:
            print("Letras falladas:", ", ".join(wrong_letters).upper())
        else:
            print("Letras falladas: Ninguna")

    def play_round(self, username, round_number, used_words):
        """Juego una ronda completa del ahorcado."""
        secret_word = self.choose_word(used_words)
        used_words.append(secret_word)

        guessed_letters = []
        wrong_letters = []
        errors = 0

        self.show_round_header(username, round_number)

        while errors < self.max_errors:
            self.show_status(secret_word, guessed_letters, wrong_letters, errors)

            user_letter = input("Introduce una letra: ").strip().lower()

            if len(user_letter) != 1 or not user_letter.isalpha():
                print("Entrada no valida. Debes introducir solo una letra.")
                continue

            if user_letter in guessed_letters or user_letter in wrong_letters:
                print("Esa letra ya la habias probado. Intenta con otra.")
                continue

            if user_letter in secret_word:
                guessed_letters.append(user_letter)
                print("¡Bien! La letra esta en la palabra.")

                if all(letter in guessed_letters for letter in secret_word):
                    print("\n" + "-" * 55)
                    print("¡Enhorabuena! Has acertado la palabra.")
                    print(f"Palabra resuelta: {self.show_word_progress(secret_word, guessed_letters)}")
                    print("-" * 55)

                    return {
                        "word": secret_word,
                        "user_trys": errors,
                        "victory": True,
                        "score": 1
                    }
            else:
                wrong_letters.append(user_letter)
                errors += 1
                print("No esta la letra. Pierdes un intento.")

        print(self.hangman_states[errors])
        print("\n" + "-" * 55)
        print("Has agotado todos los intentos.")
        print(f"La palabra correcta era: {secret_word.upper()}")
        print("-" * 55)

        return {
            "word": secret_word,
            "user_trys": errors,
            "victory": False,
            "score": 0
        }

    def save_game(self, game_id, username, start_date, end_date, final_score):
        """Guardo la informacion final de la partida en games.csv."""
        with open("games.csv", mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([game_id, username, start_date, end_date, final_score])

    def save_round(self, game_id, word, username, round_id, user_trys, victory):
        """Guardo la informacion de cada ronda en rounds_in_games.csv."""
        with open("rounds_in_games.csv", mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([game_id, word, username, round_id, user_trys, victory])

    def show_final_message(self, username, final_score):
        """Muestro el resumen final de la partida."""
        print("\n" + "=" * 55)
        print("                 FIN DE LA PARTIDA")
        print("=" * 55)
        print(f"Jugador: {username}")
        print(f"Puntuacion final: {final_score} de 3")

        if final_score == 3:
            print("Resultado excelente. Has completado una gran partida.")
        elif final_score == 2:
            print("Muy buen resultado. Has estado cerca de la partida perfecta.")
        elif final_score == 1:
            print("Has conseguido una ronda. Puedes mejorar en la siguiente partida.")
        else:
            print("Esta vez no ha habido suerte. Intentalo de nuevo.")

        print("Resultados guardados correctamente en los ficheros CSV.")
        print("=" * 55)

    def play_game(self):
        """Ejecuto una partida completa de 3 rondas y guardo sus resultados."""
        print("=" * 55)
        print("             BIENVENIDA AL JUEGO DEL AHORCADO")
        print("=" * 55)
        print("Tendras que superar 3 rondas adivinando una palabra en cada una.")
        print(f"Dispones de {self.max_errors} errores maximos por ronda.")
        print("=" * 55)

        username = input("Introduce tu nombre de usuario: ").strip()

        while not username:
            username = input("El nombre de usuario no puede estar vacio. Introducelo de nuevo: ").strip()

        game_id = str(uuid4())
        start_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        used_words = []
        round_results = []
        final_score = 0

        for round_number in range(1, 4):
            result = self.play_round(username, round_number, used_words)
            round_results.append(result)
            final_score += result["score"]

            self.save_round(
                game_id=game_id,
                word=result["word"],
                username=username,
                round_id=round_number,
                user_trys=result["user_trys"],
                victory=result["victory"]
            )

        end_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        self.save_game(
            game_id=game_id,
            username=username,
            start_date=start_date,
            end_date=end_date,
            final_score=final_score
        )

        self.show_final_message(username, final_score)

        return username, round_results, final_score