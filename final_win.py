from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout


class FinalWin(QWidget):
    def __init__(self, restart_game):
        super().__init__()
        self.restart_game = restart_game
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Star Collector - Game Over")
        self.resize(500, 600)

        self.result_label = QLabel("")
        self.result_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.result_label.setStyleSheet("font-size: 30px; font-weight: bold; color: #34495e;")

        self.score_label = QLabel("")
        self.score_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.score_label.setStyleSheet("font-size: 20px; color: #34495e;")

        restart_btn = QPushButton("Play Again")
        restart_btn.setStyleSheet(
            "font-size: 18px; padding: 12px; background-color: #2980b9; color: white; border-radius: 8px;"
        )
        restart_btn.clicked.connect(self.restart_game)

        layout = QVBoxLayout()
        layout.addStretch()
        layout.addWidget(self.result_label)
        layout.addSpacing(15)
        layout.addWidget(self.score_label)
        layout.addSpacing(30)
        layout.addWidget(restart_btn)
        layout.addStretch()
        self.setLayout(layout)

    def set_result(self, won, score):
        if won:
            self.result_label.setText("YOU WIN!")
            self.result_label.setStyleSheet("font-size: 30px; font-weight: bold; color: #27ae60;")
        else:
            self.result_label.setText("GAME OVER")
            self.result_label.setStyleSheet("font-size: 30px; font-weight: bold; color: #c0392b;")
        self.score_label.setText(f"Final Score: {score}")