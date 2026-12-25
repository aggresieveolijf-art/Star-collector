import sys
from PyQt6.QtWidgets import QApplication
from start_win import StartWin
from game_win import GameWin
from final_win import FinalWin


class GameController:
    def __init__(self):
        self.start_screen = StartWin(self.show_game)
        self.game_screen = GameWin(self.show_final)
        self.final_screen = FinalWin(self.show_game)

    def show_start(self):
        self.start_screen.show()

    def show_game(self):
        self.start_screen.hide()
        self.final_screen.hide()
        self.game_screen.show()
        self.game_screen.setFocus()
        self.game_screen.start_new_game()

    def show_final(self, won, score):
        self.game_screen.hide()
        self.final_screen.set_result(won, score)
        self.final_screen.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    controller = GameController()
    controller.show_start()
    sys.exit(app.exec())