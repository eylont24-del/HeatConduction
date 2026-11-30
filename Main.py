from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QAbstractSpinBox,
    QApplication,
    QDoubleSpinBox,
    QLabel,
    QPushButton,
    QSlider,
    QWidget,
)


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer")
        self.resize(800, 480)

        self.body1_label = QLabel(self)
        self.body1_label.setGeometry(150, 100, 100,180)
        self.body1_label.setStyleSheet('background-color: red;')

        self.body2_label = QLabel(self)
        self.body2_label.setGeometry(550, 100, 100, 180)
        self.body2_label.setStyleSheet('background-color: lightred;')        

        self.rod_label = QLabel(self)
        self.rod_label.setGeometry(250, 175, 300, 30)
        self.rod_label.setStyleSheet('background-color: gray;')

        self.rod_conductivity_label = QLabel("Conductivity", self)
        self.rod_conductivity_label.setGeometry(330, 215, 140, 20)
        self.rod_conductivity = QDoubleSpinBox(self)
        self.rod_conductivity.setGeometry(330, 235, 140, 30)
        self.rod_conductivity.setRange(0.01, 1_000_000)
        self.rod_conductivity.setDecimals(2)
        self.rod_conductivity.setSuffix(" W/°C")
        self.rod_conductivity.setValue(1.0)

        self.start_button = QPushButton("start", self)
        self.start_button.setGeometry(270, 275, 80, 30)
        self.start_button.setCheckable(True)

        self.graphs_button = QPushButton("graphs", self)
        self.graphs_button.setGeometry(360, 275, 80, 30)

        self.about_button = QPushButton("about", self)
        self.about_button.setGeometry(450, 275, 80, 30)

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

        self.body1_mass_label = QLabel("Mass1", self)
        self.body1_mass_label.setGeometry(110, 340, 180, 20)
        self.body1_mass = QDoubleSpinBox(self)
        self.body1_mass.setGeometry(110, 360, 180, 30)
        self.body1_mass.setRange(0.01, 1_000_000)
        self.body1_mass.setDecimals(2)
        self.body1_mass.setSuffix(" kg")
        self.body1_mass.setValue(100)

        self.body1_h_label = QLabel("Specific heat (h)", self)
        self.body1_h_label.setGeometry(110, 395, 180, 20)
        self.body1_h = QDoubleSpinBox(self)
        self.body1_h.setGeometry(110, 415, 180, 30)
        self.body1_h.setRange(0.01, 1_000_000)
        self.body1_h.setDecimals(2)
        self.body1_h.setSuffix(" J/(kg·°C)")
        self.body1_h.setValue(0.15)

        self.body2_mass_label = QLabel("Mass2", self)
        self.body2_mass_label.setGeometry(510, 340, 180, 20)
        self.body2_mass = QDoubleSpinBox(self)
        self.body2_mass.setGeometry(510, 360, 180, 30)
        self.body2_mass.setRange(0.01, 1_000_000)
        self.body2_mass.setDecimals(2)
        self.body2_mass.setSuffix(" kg")
        self.body2_mass.setValue(100)

        self.body2_h_label = QLabel("Specific heat (h)", self)
        self.body2_h_label.setGeometry(510, 395, 180, 20)
        self.body2_h = QDoubleSpinBox(self)
        self.body2_h.setGeometry(510, 415, 180, 30)
        self.body2_h.setRange(0.01, 1_000_000)
        self.body2_h.setDecimals(2)
        self.body2_h.setSuffix(" J/(kg·°C)")
        self.body2_h.setValue(0.15)

        self.body1_slider.valueChanged.connect(self.body1_temperature.setValue)
        self.body1_slider.setValue(200)
        self.body2_slider.valueChanged.connect(self.body2_temperature.setValue)
        self.body2_slider.setValue(0)


app=QApplication()
window= HeatTransfer()
window.show()
app.exec()