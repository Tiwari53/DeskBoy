
import sys

from PySide6.QtWidgets import QApplication
from PySide6.QtQuickWidgets import QQuickWidget
from PySide6.QtCore import QUrl

from backend.animation_3d import WalkController


app = QApplication(sys.argv)

animator = WalkController()

view = QQuickWidget()
view.setResizeMode(QQuickWidget.ResizeMode.SizeRootObjectToView)

view.setInitialProperties({
    "deskboyAnimator": animator
})

view.setSource(QUrl.fromLocalFile("ui/deskboy_3d.qml"))

if view.status() == QQuickWidget.Status.Error:
    for error in view.errors():
        print(error.toString())
    sys.exit(1)

view.resize(900, 700)
view.show()

animator.start()

sys.exit(app.exec())
