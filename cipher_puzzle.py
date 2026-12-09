from escape_puzzle import EscapePuzzle

class CipherPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Cipher Terminal", "PISAY")

    def siplay_puzzle(self):
        print("==== CIPHER TERMINAL ====")
        print(" \n DEcode the encrypted message:")
        print("QJTBZ")
        print("HINT:Move each letter one position backward in the alphabet.")

    def check_answer(self, user_answer):

        if self.get_status() or self.is_locked_out():
            return False

        correct_answer = user_answer
        if self.is_correct(correct_answer):
            self.mark_solved
            return True
        else:
            self.record_attempt
            return False

        