from escape_puzzle import EscapePuzzle

class LogicPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Logic Console", 15)

    def display_puzzle(self):
        print("==== LOGIC CONSOLE ====")
        print("\n A security code is multiplied by 3,")
        print("then increased by 12.")
        print("The result is 57.")
        print("\n What is the original security code?")

    def check_answer(self, user_answer):
        if self.get_status() or self.is_locked_out():
            return False

        correct_answer = user_answer

        try:
            number_answer = int(correct_answer)
            if self.is_correct(number_answer):
                self.mark_solved()
                return True
            else:
                self.record_attempt()
                return False
        
        except ValueError:
            self.record_attempt ()
            return False
    





        
