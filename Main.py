from PySide6.QtWidgets import QWidget , QApplication, QLabel


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer")
        self.resize(500 , 800)

        self.body1_label = QLabel(self)
        self.body1_label.setGeometry(150, 100, 100,180)
        self.body1_label.setStyleSheet('background-color: red;')

        self.body2_label = QLabel(self)
        self.body2_label.setGeometry(550, 100, 100,180)
        self.body2_label.setStyleSheet('background-color: lightred;')        

        self.rod_label = QLabel(self)
        self.rod_label.setGeometry(250, 175, 300, 30)
        self.rod_label.setStyleSheet('background-color: gray;')


app=QApplication()
window= HeatTransfer()
window.show()
app.exec()