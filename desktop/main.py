import sys
from PySide6.QtWidgets import QApplication, QWidget

app = QApplication(sys.argv)

window = QWidget()
window.resize(1000, 600)
window.setWindowTitle("Inventario")

window.show()

sys.exit(app.exec())