from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QFileDialog, QSlider
)
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput
from PyQt6.QtMultimediaWidgets import QVideoWidget
from PyQt6.QtCore import QUrl, Qt, pyqtSignal


class PlayerWidget(QWidget):
    # Emitted when user requests to go back to the upload page
    backRequested = pyqtSignal()
    def __init__(self):
        super().__init__()

        self.layout = QVBoxLayout()

        # Видео (средний приоритет — займёт большую часть, но не слишком много)
        self.video_widget = QVideoWidget()
        # stretch=5 — баланс между оригиналом и текущим большим видео
        self.layout.addWidget(self.video_widget, 5)

        # Субтитры (заглушка) — уменьшаем высоту и даём небольшой stretch
        self.subtitle_label = QLabel("Перевод появится здесь")
        self.subtitle_label.setObjectName("subtitle_label")
        self.subtitle_label.setWordWrap(True)
        # Немного увеличим максимальную высоту, но всё ещё ограничим область перевода
        self.subtitle_label.setMaximumHeight(120)
        # даём небольшой, но заметный stretch (2)
        self.layout.addWidget(self.subtitle_label, 2)

        # Кнопки и дорожка воспроизведения (похожее на YouTube)
        # (кнопка "Открыть видео" убрана с страницы плеера — загрузка делается
        # на странице загрузки)
        # Объединённая кнопка Play/Pause (иконки ▶ / ❚❚ для YouTube-подобного вида)
        self.play_pause_button = QPushButton("▶")
        self.play_pause_button.setCheckable(True)
        # Размер кнопки фиксирован, но иконки внутри будут менять размер
        self.play_pause_button.setFixedWidth(48)
        self.play_pause_button.setFixedHeight(36)
        # По умолчанию — крупный треугольник (play)
        self.play_pause_button.setStyleSheet("font-size: 20px;")
        self.play_pause_button.setToolTip("Play / Pause")

        # Ползунок позиции и метки времени
        self.position_label = QLabel("0:00")
        self.total_label = QLabel("0:00")
        self.position_slider = QSlider(Qt.Orientation.Horizontal)
        self.position_slider.setRange(0, 0)
        self.position_slider.setSingleStep(1000)

        # Компоновка: слева — кнопки (Назад, play/pause перед дорожкой), справа — дорожка с метками
        buttons_layout = QHBoxLayout()
        # Back button to return to upload page
        self.back_button = QPushButton("Назад")
        self.back_button.setToolTip("Вернуться на страницу загрузки")
        buttons_layout.addWidget(self.back_button)
        buttons_layout.addWidget(self.play_pause_button)

        track_layout = QHBoxLayout()
        track_layout.addLayout(buttons_layout)
        track_layout.addWidget(self.position_label)
        track_layout.addWidget(self.position_slider, 1)
        track_layout.addWidget(self.total_label)

        self.layout.addLayout(track_layout)

        self.setLayout(self.layout)

        # Плеер
        self.player = QMediaPlayer()
        self.audio = QAudioOutput()
        self.player.setAudioOutput(self.audio)
        self.player.setVideoOutput(self.video_widget)

    # Сигналы
    # Toggle play/pause
        self.play_pause_button.toggled.connect(self._on_play_pause_toggled)
        # Back button emits backRequested signal
        self.back_button.clicked.connect(self._on_back_clicked)

        # Slider и время
        self._seeking = False
        self.player.positionChanged.connect(self._on_position_changed)
        self.player.durationChanged.connect(self._on_duration_changed)

        self.position_slider.sliderPressed.connect(self._on_slider_pressed)
        self.position_slider.sliderReleased.connect(self._on_slider_released)
        self.position_slider.sliderMoved.connect(self._on_slider_moved)

    def open_file(self):
        file_name, _ = QFileDialog.getOpenFileName(self, "Выбрать видео")
        if file_name:
            self.player.setSource(QUrl.fromLocalFile(file_name))

    def pause_video(self):
        self.player.pause()

        self.subtitle_label.setText("Здесь будет перевод текущего кадра")

    def load_file(self, file_path: str, autoplay: bool = True):
        """Load a file into the player. Called by the Upload page when a file is chosen.

        If autoplay is True the player will start playing immediately and the
        play/pause button will be toggled to the playing state.
        """
        if file_path:
            self.player.setSource(QUrl.fromLocalFile(file_path))
            # reset slider state until duration is known
            self.position_slider.setRange(0, 0)
            self.position_label.setText("0:00")
            self.total_label.setText("0:00")
            if autoplay:
                self.play_pause_button.setChecked(True)
                self.player.play()

    # ----- slider / time handling -----
    def _on_duration_changed(self, duration: int):
        # duration in milliseconds
        self.position_slider.setRange(0, max(0, duration))
        self.total_label.setText(self._format_time(duration))

    def _on_position_changed(self, position: int):
        if not self._seeking:
            # update slider and current time
            self.position_slider.setValue(position)
            self.position_label.setText(self._format_time(position))

    def _on_slider_pressed(self):
        self._seeking = True

    def _on_slider_released(self):
        # seek to slider value
        value = self.position_slider.value()
        self.player.setPosition(value)
        self._seeking = False

    def _on_slider_moved(self, value: int):
        # while dragging, show time
        self.position_label.setText(self._format_time(value))

    def _format_time(self, ms: int) -> str:
        if ms is None or ms <= 0:
            return "0:00"
        seconds = ms // 1000
        m, s = divmod(seconds, 60)
        return f"{m}:{s:02d}"

    def _on_play_pause_toggled(self, checked: bool):
        """Handle toggling the play/pause button."""
        if checked:
            # button checked -> playing
            self.player.play()
            # use pause icon (smaller so it doesn't appear stretched)
            self.play_pause_button.setText("❚❚")
            # make pause glyphs smaller so they look like two slim bars
            self.play_pause_button.setStyleSheet("font-size: 12px;")
        else:
            # unchecked -> paused
            self.player.pause()
            # use play icon (larger triangle)
            self.play_pause_button.setText("▶")
            self.play_pause_button.setStyleSheet("font-size: 20px;")

    def _on_back_clicked(self):
        """Pause playback and notify that user wants to go back to upload page."""
        try:
            self.player.pause()
        except Exception:
            pass
        # Ensure button shows play state
        try:
            self.play_pause_button.setChecked(False)
            self.play_pause_button.setText("▶")
        except Exception:
            pass
        self.backRequested.emit()