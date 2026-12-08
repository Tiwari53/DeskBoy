import sys

from PySide6.QtWidgets import QApplication
from ui.desktop_pet import DeskBoy

app = QApplication(sys.argv)

app.setQuitOnLastWindowClosed(True)

window = DeskBoy()
window.show()

print("DeskBoy started!")

exit_code = app.exec()

print("DeskBoy closed successfully!")

sys.exit(exit_code)