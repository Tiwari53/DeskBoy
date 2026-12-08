
import math

from PySide6.QtCore import QObject, QTimer, Signal


class WalkController(QObject):

    walkChanged = Signal(float, float, float, float)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.phase = 0.0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_walk)

    def start(self):
        self.timer.start(30)

    def stop(self):
        self.timer.stop()

    def update_walk(self):
        self.phase += 0.25

        movement = math.sin(self.phase)

        # Legs swing in opposite directions
        left_leg = 25 * movement
        right_leg = -left_leg

        # Arms swing opposite to the legs
        left_arm = -20 * movement
        right_arm = -left_arm

        self.walkChanged.emit(
            left_leg,
            right_leg,
            left_arm,
            right_arm
        )
