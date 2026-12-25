from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout


class StartWin(QWidget):
    def __init__(self, switch_to_game):
        super().__init__()
        self.switch_to_game = switch_to_game
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Star Collector - Start")
        self.resize(500, 600)

        title = QLabel("STAR COLLECTOR")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 28px; font-weight: bold; color: #2c3e50;")

        instructions = QLabel(
            "Use the LEFT and RIGHT arrow keys to move.\n"
            "Catch Stars 'STAR' (+10 pts) and dodge Asteroids 'ASTEROID' (-1 life).\n\n"
            "Level 1 Goal: 100 points\n"
            "Level 2 Goal: 250 points"
        )
        instructions.setAlignment(Qt.AlignmentFlag.AlignCenter)
        instructions.setStyleSheet("font-size: 16px; color: #34495e;")

        start_btn = QPushButton("Start Game")
        start_btn.setStyleSheet(
            "font-size: 18px; padding: 12px; background-color: #27ae60; color: white; border-radius: 8px;"
        )
        start_btn.clicked.connect(self.switch_to_game)

        layout = QVBoxLayout()
        layout.addStretch()
        layout.addWidget(title)
        layout.addSpacing(20)
        layout.addWidget(instructions)
        layout.addSpacing(30)
        layout.addWidget(start_btn)
        layout.addStretch()
        self.setLayout(layout)