from PyQt6.QtWidgets import QMainWindow, QStackedWidget
from ui.player_widget import PlayerWidget
from ui.upload_widget import UploadWidget


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Video Translator MVP")
        self.setGeometry(200, 200, 800, 600)

        # Stacked layout: first page is upload/landing, second is the player
        self.stack = QStackedWidget()
        self.upload_page = UploadWidget()
        self.player_page = PlayerWidget()

        self.stack.addWidget(self.upload_page)
        self.stack.addWidget(self.player_page)

        self.setCentralWidget(self.stack)

        # When a file is selected on the upload page, switch to the player and load
        self.upload_page.fileSelected.connect(self._on_file_selected)
        # When player requests to go back, show upload page
        self.player_page.backRequested.connect(self._on_back_requested)

    def _on_file_selected(self, file_path: str):
        # load without autoplay by default (autoplay optional)
        self.player_page.load_file(file_path, autoplay=False)
        self.stack.setCurrentWidget(self.player_page)

    def _on_back_requested(self):
        # Pause player and return to upload page
        try:
            self.player_page.player.pause()
            # reset play button state
            if hasattr(self.player_page, 'play_pause_button'):
                self.player_page.play_pause_button.setChecked(False)
        except Exception:
            pass
        self.stack.setCurrentWidget(self.upload_page)
