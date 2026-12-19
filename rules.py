
class Hirsipuu:
    def __init__(self, word):
        self.word = word.lower()
        self.guessed_letters = []
        self.wrong_guesses = 0

    def guess(self, letter):
        letter = letter.lower()
        if letter in self.guessed_letters:
            return "jo_arvattu"
        self.guessed_letters.append(letter)
        if letter in self.word:
            return "oikein"
        
        else:
            self.wrong_guesses += 1
            return "vaarin"

    def get_display_word(self):
        return " ".join(
            [c if c in self.guessed_letters else "_" for c in self.word]
        )

    def is_won(self):
        return all(c in self.guessed_letters for c in self.word)

    def is_lost(self):
        return self.wrong_guesses >= 6
