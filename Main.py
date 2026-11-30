from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QAbstractSpinBox,
    QApplication,
    QDoubleSpinBox,
    QLabel,
    QSlider,
    QWidget,
)


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer")
        self.resize(800, 450)

        self.body1_label = QLabel(self)
        self.body1_label.setGeometry(150, 100, 100,180)
        self.body1_label.setStyleSheet('background-color: red;')

        self.body2_label = QLabel(self)
        self.body2_label.setGeometry(550, 100, 100, 180)
        self.body2_label.setStyleSheet('background-color: lightred;')        

        self.rod_label = QLabel(self)
        self.rod_label.setGeometry(250, 175, 300, 30)
        self.rod_label.setStyleSheet('background-color: gray;')

        self.body1_slider = QSlider(Qt.Orientation.Vertical, self)
        self.body1_slider.setGeometry(110, 100, 30, 180)
        self.body1_slider.setRange(0, 200)

        self.body2_slider = QSlider(Qt.Orientation.Vertical, self)
        self.body2_slider.setGeometry(660, 100, 30, 180)
        self.body2_slider.setRange(0, 200)

        self.body1_temperature = QDoubleSpinBox(self)
        self.body1_temperature.setGeometry(150, 300, 100, 30)
        self.body1_temperature.setRange(0, 200)
        self.body1_temperature.setDecimals(1)
        self.body1_temperature.setSuffix(" °C")
        self.body1_temperature.setReadOnly(True)
        self.body1_temperature.setButtonSymbols(
            QAbstractSpinBox.ButtonSymbols.NoButtons
        )
        self.body1_temperature.setValue(200)

        self.body2_temperature = QDoubleSpinBox(self)
        self.body2_temperature.setGeometry(550, 300, 100, 30)
        self.body2_temperature.setRange(0, 200)
        self.body2_temperature.setDecimals(1)
        self.body2_temperature.setSuffix(" °C")
        self.body2_temperature.setReadOnly(True)
        self.body2_temperature.setButtonSymbols(
            QAbstractSpinBox.ButtonSymbols.NoButtons
        )
        self.body2_temperature.setValue(0)

        self.body1_slider.valueChanged.connect(self.body1_temperature.setValue)
        self.body1_slider.setValue(200)
        self.body2_slider.valueChanged.connect(self.body2_temperature.setValue)
        self.body2_slider.setValue(0)


app=QApplication()
window= HeatTransfer()
window.show()
app.exec()