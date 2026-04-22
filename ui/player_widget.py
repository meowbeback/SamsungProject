from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog
)
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput
from PyQt6.QtMultimediaWidgets import QVideoWidget
from PyQt6.QtCore import QUrl


class PlayerWidget(QWidget):
    def __init__(self):
        super().__init__()

        self.layout = QVBoxLayout()

        # Видео
        self.video_widget = QVideoWidget()
        self.layout.addWidget(self.video_widget)

        # Субтитры (заглушка)
        self.subtitle_label = QLabel("Перевод появится здесь")
        self.subtitle_label.setStyleSheet(
            "background-color: black; color: white; padding: 10px;"
        )
        self.layout.addWidget(self.subtitle_label)

        # Кнопки
        self.open_button = QPushButton("Открыть видео")
        self.play_button = QPushButton("Play")
        self.pause_button = QPushButton("Pause")

        self.layout.addWidget(self.open_button)
        self.layout.addWidget(self.play_button)
        self.layout.addWidget(self.pause_button)

        self.setLayout(self.layout)

        # Плеер
        self.player = QMediaPlayer()
        self.audio = QAudioOutput()
        self.player.setAudioOutput(self.audio)
        self.player.setVideoOutput(self.video_widget)

        # Сигналы
        self.open_button.clicked.connect(self.open_file)
        self.play_button.clicked.connect(self.player.play)
        self.pause_button.clicked.connect(self.pause_video)

    def open_file(self):
        file_name, _ = QFileDialog.getOpenFileName(self, "Выбрать видео")
        if file_name:
            self.player.setSource(QUrl.fromLocalFile(file_name))

    def pause_video(self):
        self.player.pause()

        self.subtitle_label.setText("Здесь будет перевод текущего кадра")