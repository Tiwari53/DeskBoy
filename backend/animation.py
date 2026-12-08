from PySide6.QtCore import QObject, QTimer, Signal, Qt
from PySide6.QtGui import QPixmap

class AnimationController(QObject):

    frame_changed = Signal(QPixmap)

    def __init__(self, frames, parent=None):
        super().__init__(parent)

        self.frames = frames
        self.current_frame = 0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.next_frame)
        self.timer.start(150)

    def next_frame(self):
        self.current_frame = (
            self.current_frame + 1
        ) % len(self.frames)

        pixmap = QPixmap(
            self.frames[self.current_frame]
        )

        pixmap = pixmap.scaled(
            200,
            200,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )

        self.frame_changed.emit(pixmap)