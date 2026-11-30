from PySide6.QtWidgets import QApplication ,QLabel, QDoubleSpinBox ,QWidget 

class  About_window(QWidget):

    def __init__(self):
        super().__init__()
        self.setWindowTitle('About')

if __name__ == '__main__':
    app = QApplication()
    window = About_window()
    window.show()
    app.exec()