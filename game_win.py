import random
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtWidgets import QWidget, QLabel


class FallingItem:
    def __init__(self, parent, x, item_type):
        self.item_type = item_type
        text = "STAR" if item_type == "star" else "ASTEROID"
        color = "#f1c40f" if item_type == "star" else "#e74c3c"
        self.label = QLabel(text, parent)
        self.label.setStyleSheet(
            f"font-size: 18px; font-weight: bold; color: {color}; background: transparent;"
        )
        self.label.adjustSize()
        self.label.move(x, 40)
        self.label.show()

    def move_down(self, speed):
        self.label.move(self.label.x(), self.label.y() + speed)


class GameWin(QWidget):
    def __init__(self, switch_to_final):
        super().__init__()
        self.switch_to_final = switch_to_final
        self.setWindowTitle("Star Collector - Playing")
        self.resize(500, 600)
        self.setStyleSheet("background-color: #1a1a2e; color: white;")

        self.hud = QLabel(self)
        self.hud.setStyleSheet("font-size: 16px; font-weight: bold; padding: 10px;")
        self.hud.resize(500, 40)

        self.player = QLabel("SHIP", self)
        self.player.setStyleSheet(
            "font-size: 22px; font-weight: bold; color: #3498db; background: transparent;"
        )
        self.player.adjustSize()

        self.items = []
        self.game_timer = QTimer(self)
        self.game_timer.timeout.connect(self.update_game)

        self.spawn_timer = QTimer(self)
        self.spawn_timer.timeout.connect(self.spawn_item)

        self.score = 0
        self.lives = 3
        self.level = 1
        self.fall_speed = 6

    def start_new_game(self):
        self.clear_items()
        self.score = 0
        self.lives = 3
        self.level = 1
        self.fall_speed = 6
        self.player.move(215, 530)
        self.update_hud()
        self.spawn_timer.setInterval(750)
        self.game_timer.start(30)
        self.spawn_timer.start(750)

    def clear_items(self):
        for item in self.items:
            item.label.deleteLater()
        self.items.clear()

    def update_hud(self):
        self.hud.setText(f"Score: {self.score}  |  Lives: {self.lives}  |  Level: {self.level}")

    def spawn_item(self):
        if not self.game_timer.isActive():
            return
        x = random.randint(20, max(25, self.width() - 70))
        item_type = random.choice(["star", "star", "asteroid"])
        self.items.append(FallingItem(self, x, item_type))

    def keyPressEvent(self, event):
        step = 25
        if event.key() == Qt.Key.Key_Left:
            new_x = max(10, self.player.x() - step)
            self.player.move(new_x, self.player.y())
        elif event.key() == Qt.Key.Key_Right:
            new_x = min(self.width() - self.player.width() - 10, self.player.x() + step)
            self.player.move(new_x, self.player.y())

    def update_game(self):
        if not self.game_timer.isActive():
            return

        player_rect = self.player.geometry()
        for item in self.items[:]:
            if not self.game_timer.isActive():
                return

            item.move_down(self.fall_speed)

            if item.label.geometry().intersects(player_rect):
                if item.item_type == "star":
                    self.score += 10
                else:
                    self.lives -= 1
                item.label.deleteLater()
                if item in self.items:
                    self.items.remove(item)
                self.update_hud()
                if self.check_progress():
                    return
            elif item.label.y() > self.height():
                item.label.deleteLater()
                if item in self.items:
                    self.items.remove(item)

        if self.game_timer.isActive():
            self.update_hud()

    def check_progress(self):
        if self.lives <= 0:
            self.end_game(won=False)
            return True
        if self.level == 1 and self.score >= 100:
            self.level = 2
            self.fall_speed = 10
            self.spawn_timer.setInterval(500)
        elif self.level == 2 and self.score >= 250:
            self.end_game(won=True)
            return True
        return False

    def end_game(self, won):
        self.game_timer.stop()
        self.spawn_timer.stop()
        self.clear_items()
        self.switch_to_final(won, self.score)