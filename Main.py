from PySide6.QtWidgets import QWidget


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer")
        