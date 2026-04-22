from PyQt6.QtWidgets import QMainWindow
from ui.player_widget import PlayerWidget

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Video Translator MVP")
        self.setGeometry(200, 200, 800, 600)

        self.player = PlayerWidget()
        self.setCentralWidget(self.player)
