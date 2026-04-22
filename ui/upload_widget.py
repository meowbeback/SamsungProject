from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog
from PyQt6.QtCore import pyqtSignal, Qt, QUrl, QSize, QVariantAnimation, QEvent
from PyQt6.QtGui import QIcon
from pathlib import Path


class UploadWidget(QWidget):
    """A simple upload / landing page that emits the selected file path.

    This widget is intended to be the first page the user sees. After the user
    selects a video file, the `fileSelected` signal emits the file path so a
    parent (for example `MainWindow`) can switch to the player page and start
    playback.
    """

    fileSelected = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()

        label = QLabel("Загрузите видео для воспроизведения")
        # Increased font size by 10pt (from 16 -> 26)
        label.setStyleSheet("font-size: 26px; padding: 12px;")

        # Upload button will show the icon (iconUpload.png) and be sized
        # responsively in resizeEvent so it occupies approximately 1/3 of the
        # widget height and 2/3 of the widget width.
        self.open_button = QPushButton()
        self.open_button.setToolTip("Выбрать видеофайл")
        self.open_button.clicked.connect(self.open_file)

        # Try to load the bundled icon from the same folder as this file
        icon_path = Path(__file__).resolve().parent / "iconUpload.png"
        if icon_path.exists():
            self._upload_icon = QIcon(str(icon_path))
            self.open_button.setIcon(self._upload_icon)
            # prefer icon-only button when image is available
            try:
                self.open_button.setText("")
            except Exception:
                pass
            # default base icon size (will be updated in resizeEvent)
            self._base_icon_size = (48, 48)
        else:
            # Fallback to text if the icon isn't available
            self.open_button.setText("Загрузить видео")

        # Enable drag & drop on the upload widget
        self.setAcceptDrops(True)

        hint = QLabel("Или перетащите файл сюда")
        # Increased font size by 10pt (from 12 -> 22)
        hint.setStyleSheet("color: gray; font-size: 22px; padding: 6px;")

        layout.addWidget(label, alignment=Qt.AlignmentFlag.AlignHCenter)
        # center the big upload button
        layout.addWidget(self.open_button, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(hint, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addStretch(1)

        self.setLayout(layout)

        # Hover animation: slightly enlarge the icon on hover.
        self._hover_anim = QVariantAnimation(self)
        self._hover_anim.setDuration(160)
        self._hover_anim.setStartValue(1.0)
        self._hover_anim.setEndValue(1.0)
        self._hover_anim.valueChanged.connect(self._on_hover_anim)

        # Install event filter on the button to detect enter/leave
        self.open_button.installEventFilter(self)

    def dragEnterEvent(self, event):
        """Accept drag of local files."""
        if event.mimeData().hasUrls():
            # Only accept if at least one URL is a local file
            for url in event.mimeData().urls():
                if url.isLocalFile():
                    event.acceptProposedAction()
                    return
        event.ignore()

    def dropEvent(self, event):
        """Handle file drop and emit first local file path."""
        if event.mimeData().hasUrls():
            for url in event.mimeData().urls():
                if url.isLocalFile():
                    path = url.toLocalFile()
                    self.fileSelected.emit(path)
                    event.acceptProposedAction()
                    return
        event.ignore()

    def open_file(self):
        file_name, _ = QFileDialog.getOpenFileName(self, "Выбрать видео")
        if file_name:
            self.fileSelected.emit(file_name)

    def resizeEvent(self, event):
        """Resize the upload button to ~1/3 of widget height and ~2/3 of width.

        Also update the icon size to fit nicely inside the button.
        """
        super().resizeEvent(event)
        w = max(80, int(self.width() * 2 / 3))
        h = max(40, int(self.height() / 3))
        try:
            # set a fixed size so the button occupies the intended fraction
            self.open_button.setFixedSize(w, h)
            # icon size about 45% of button size to make it visually smaller
            if hasattr(self, "_upload_icon"):
                icon_w = int(w * 0.45)
                icon_h = int(h * 0.45)
                self.open_button.setIconSize(QSize(icon_w, icon_h))
                # remember base icon size for hover animation
                self._base_icon_size = (icon_w, icon_h)
        except Exception:
            pass

    def _on_hover_anim(self, factor):
        """Called when hover animation updates; factor is float scale relative to base."""
        try:
            if hasattr(self, "_base_icon_size") and factor is not None:
                bw, bh = self._base_icon_size
                f = float(factor)
                self.open_button.setIconSize(QSize(int(bw * f), int(bh * f)))
        except Exception:
            pass

    def eventFilter(self, obj, event):
        # handle hover enter/leave for the upload button
        if obj is self.open_button:
            # only animate when we have a base icon size
            if not hasattr(self, "_base_icon_size"):
                return super().eventFilter(obj, event)

            if event.type() == QEvent.Type.Enter:
                # animate to slightly larger
                try:
                    self._hover_anim.stop()
                    cv = self._hover_anim.currentValue()
                    start_val = float(cv) if cv is not None else 1.0
                    self._hover_anim.setStartValue(start_val)
                except Exception:
                    self._hover_anim.setStartValue(1.0)
                self._hover_anim.setEndValue(1.12)
                self._hover_anim.start()
                return False
            elif event.type() == QEvent.Type.Leave:
                try:
                    self._hover_anim.stop()
                    cv = self._hover_anim.currentValue()
                    start_val = float(cv) if cv is not None else 1.12
                    self._hover_anim.setStartValue(start_val)
                except Exception:
                    self._hover_anim.setStartValue(1.12)
                self._hover_anim.setEndValue(1.0)
                self._hover_anim.start()
                return False
        return super().eventFilter(obj, event)
