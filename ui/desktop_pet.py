from PySide6.QtWidgets import QApplication, QWidget, QLabel
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt, QTimer
from backend.animation import AnimationController

class DeskBoy(QWidget):

    def __init__(self):
        super().__init__()

        # Window settings
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )

        self.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground
        )

        # Load character
        self.character = QLabel(self)
        self.character.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.frames = [
            "assets/idle/eyes_open.png",
            "assets/idle/eyes_open.png",
            "assets/idle/eyes_open.png",
            "assets/idle/eyes_open.png",
            "assets/idle/eyes_open.png",
            "assets/idle/eyes_open.png",
            "assets/idle/eyes_open.png",
            "assets/idle/eyes_open.png",
            "assets/idle/eyes_open.png",
            "assets/idle/eyes_open.png",
            "assets/idle/eyes_open.png",
            "assets/idle/eyes_open.png",
            "assets/idle/eyes_open.png",
            "assets/idle/eyes_open.png",
            "assets/idle/eyes_closed.png"
        ]

        self.animation = AnimationController(
                self.frames,
                self
            )

        self.animation.frame_changed.connect(
            self.character.setPixmap
        )
        
        pixmap = QPixmap(self.frames[0])

        if pixmap.isNull():
            raise FileNotFoundError("character.png not found!")

        pixmap = pixmap.scaled(
            200,
            200,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )

        self.character.setPixmap(pixmap)
        self.character.resize(pixmap.size())

        self.resize(pixmap.size())

        # Mouse dragging
        self.drag_position = None

    def mousePressEvent(self, event):

        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_position = (
                event.globalPosition().toPoint()
                - self.frameGeometry().topLeft()
            )

        elif event.button() == Qt.MouseButton.RightButton:
            self.close()

    def mouseMoveEvent(self, event):

        if (
            event.buttons() & Qt.MouseButton.LeftButton
            and self.drag_position is not None
        ):
            self.move(
                event.globalPosition().toPoint()
                - self.drag_position
            )

    def mouseReleaseEvent(self, event):
        self.drag_position = None

    def keyPressEvent(self, event):

        if event.key() == Qt.Key.Key_Escape:
            self.close()

    def closeEvent(self, event):
        print("Closing DeskBoy...")
        event.accept()

        app = QApplication.instance()
        if app is not None:
            app.quit()