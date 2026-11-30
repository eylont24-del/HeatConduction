from PySide6.QtWidgets import QWidget , QApplication


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer")
        self.resize(500 , 800)


app=QApplication()
window= HeatTransfer()
window.show()
app.exec()