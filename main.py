import sys
from PyQt6.QtWidgets import QApplication
from ui.main_window import MainWindow

def main():
    app = QApplication(sys.argv)
    # Light theme stylesheet applied globally
    light_theme = """
    QWidget {
        background-color: #f7f7f7;
        color: #111111;
        font-family: Arial, Helvetica, sans-serif;
        font-size: 12px;
    }
    QMainWindow { background-color: #f7f7f7; }
    QLabel#subtitle_label {
        background-color: #ffffff;
        color: #111111;
        padding: 8px;
        border: 1px solid #e0e0e0;
        border-radius: 4px;
    }
    QPushButton {
        background-color: #ffffff;
        border: 1px solid #d0d0d0;
        padding: 6px 10px;
        border-radius: 6px;
    }
    QPushButton:hover { background-color: #f0f0f0; }
    QSlider::groove:horizontal { height: 6px; background: #e6e6e6; border-radius: 3px; }
    QSlider::handle:horizontal { background: #2a7ae2; width: 12px; margin: -4px 0; border-radius: 6px; }
    QVideoWidget { background-color: #000000; }
    """
    app.setStyleSheet(light_theme)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()