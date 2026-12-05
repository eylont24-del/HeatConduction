from math import sqrt

import matplotlib.pyplot as plt
import numpy as np 

from PySide6.QtCore import Qt, QTimer

from PySide6.QtWidgets import (
    QAbstractSpinBox,
    QApplication,
    QDoubleSpinBox,
    QFormLayout,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
)

from Body import Body
from Graphs import Graphs
from About import About_window

class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.setupUI()
        self.graph_window = Graphs(self)
        self.about_window = About_window()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.timer_method)

        self.body1 = None
        self.body2 = None
        self.dt = 0.01

        self.counter = 0
        self.time_list = []
        self.body1_temperatures = []
        self.body2_temperatures = []
                

    def setupUI(self):
        self.setObjectName("heatTransferWindow")
        self.setWindowTitle("Heat Transfer")
        self.resize(1000, 720)
        self.setMinimumSize(900, 680)
        self.setStyleSheet(
            """
            QWidget#heatTransferWindow {
                background-color: #f1f5f9;
                color: #172033;
                font-family: "Segoe UI";
                font-size: 14px;
            }
            QLabel#pageTitle {
                color: #0f172a;
                font-size: 28px;
                font-weight: 700;
            }
            QLabel#pageSubtitle {
                color: #64748b;
                font-size: 14px;
            }
            QFrame#simulationPanel, QFrame#controlCard {
                background-color: #ffffff;
                border: 1px solid #e2e8f0;
                border-radius: 16px;
            }
            QFrame#simulationPanel {
                background-color: #ffffff;
            }
            QLabel#bodyHot {
                background-color: #fb7185;
                border: 1px solid #f43f5e;
                border-radius: 16px;
            }
            QLabel#bodyCold {
                background-color: #38bdf8;
                border: 1px solid #0ea5e9;
                border-radius: 16px;
            }
            QLabel#rod {
                background-color: #64748b;
                border-radius: 6px;
                color: #ffffff;
                font-size: 10px;
                font-weight: 700;
            }
            QLabel#cardTitle {
                color: #334155;
                font-size: 12px;
                font-weight: 700;
            }
            QLabel#fieldLabel {
                color: #475569;
            }
            QDoubleSpinBox {
                background-color: #f8fafc;
                border: 1px solid #cbd5e1;
                border-radius: 8px;
                padding: 6px;
                min-height: 22px;
            }
            QDoubleSpinBox:focus {
                border: 1px solid #3b82f6;
            }
            QDoubleSpinBox#temperatureDisplay::up-button,
            QDoubleSpinBox#temperatureDisplay::down-button {
                width: 0;
                border: none;
            }
            QDoubleSpinBox#temperatureDisplay QLineEdit {
                background-color: transparent;
                border: none;
                color: #172033;
                padding: 0;
            }
            QPushButton {
                background-color: #e2e8f0;
                border: none;
                border-radius: 8px;
                color: #334155;
                font-weight: 600;
            }
            QPushButton:hover {
                background-color: #cbd5e1;
            }
            QPushButton#startButton {
                background-color: #2563eb;
                color: #ffffff;
            }
            QPushButton#startButton:hover {
                background-color: #1d4ed8;
            }
            QPushButton#startButton:checked {
                background-color: #16a34a;
            }
            QSlider::groove:vertical {
                background-color: #e2e8f0;
                border-radius: 3px;
                width: 6px;
            }
            QSlider::handle:vertical {
                background-color: #2563eb;
                border: 2px solid #ffffff;
                border-radius: 8px;
                height: 16px;
                margin: 0 -6px;
            }
            """
        )

        self.body1_label = QLabel()
        self.body1_label.setObjectName("bodyHot")
        self.body2_label = QLabel()
        self.body2_label.setObjectName("bodyCold")

        self.body1_slider = QSlider(Qt.Orientation.Vertical)
        self.body1_slider.setRange(0, 200)
        self.body1_slider.setFixedWidth(24)
        self.body1_slider.setFixedHeight(220)
        self.body2_slider = QSlider(Qt.Orientation.Vertical)
        self.body2_slider.setRange(0, 200)
        self.body2_slider.setFixedWidth(24)
        self.body2_slider.setFixedHeight(220)

        self.rod_label = QLabel("ROD")
        self.rod_label.setObjectName("rod")
        self.rod_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.rod_label.setFixedHeight(18)
        self.rod_label.setMinimumWidth(140)

        self.body1_temperature = self._create_temperature_input(0)
        self.body2_temperature = self._create_temperature_input(0)
        self.body1_mass = self._create_property_input(" kg", 10.0)
        self.body2_mass = self._create_property_input(" kg", 10.0)
        self.body1_c = self._create_property_input(" J/(kg·°C)", 0.4)
        self.body2_c = self._create_property_input(" J/(kg·°C)", 0.4)
        self.rod_conductivity = self._create_property_input(" W/°C", 1.0)

        self.start_button = QPushButton("start")
        self.start_button.setObjectName("startButton")
        self.start_button.setCheckable(True)
        self.graphs_button = QPushButton("graphs")
        self.graphs_button.clicked.connect(self.open_graphs)
        self.about_button = QPushButton("about")
        self.about_button.clicked.connect(self.open_about)
        self.start_button.toggled.connect(self.start_stop_button_method)
        for button in (self.start_button, self.graphs_button, self.about_button):
            button.setFixedSize(82, 36)

        page_layout = QVBoxLayout(self)
        page_layout.setContentsMargins(32, 28, 32, 28)
        page_layout.setSpacing(18)

        title = QLabel("Heat transfer")
        title.setObjectName("pageTitle")
        subtitle = QLabel("Explore thermal exchange between two bodies.")
        subtitle.setObjectName("pageSubtitle")
        page_layout.addWidget(title)
        page_layout.addWidget(subtitle)

        simulation_panel = QFrame()
        simulation_panel.setObjectName("simulationPanel")
        simulation_panel.setMinimumHeight(300)
        simulation_layout = QHBoxLayout(simulation_panel)
        simulation_layout.setContentsMargins(32, 28, 32, 28)
        simulation_layout.setSpacing(0)
        simulation_layout.addWidget(
            self.body1_slider, alignment=Qt.AlignmentFlag.AlignVCenter
        )
        simulation_layout.addSpacing(18)
        simulation_layout.addWidget(
            self.body1_label, alignment=Qt.AlignmentFlag.AlignVCenter
        )
        simulation_layout.addWidget(
            self.rod_label, 1, Qt.AlignmentFlag.AlignVCenter
        )
        simulation_layout.addWidget(
            self.body2_label, alignment=Qt.AlignmentFlag.AlignVCenter
        )
        simulation_layout.addSpacing(18)
        simulation_layout.addWidget(
            self.body2_slider, alignment=Qt.AlignmentFlag.AlignVCenter
        )
        page_layout.addWidget(simulation_panel, 1)

        controls_layout = QHBoxLayout()
        controls_layout.setSpacing(16)
        controls_layout.addWidget(
            self._create_body_card(
                "BODY 1", "Mass 1", self.body1_temperature,
                self.body1_mass, self.body1_c,
            ),
            1,
        )
        controls_layout.addWidget(self._create_connection_card(), 1)
        controls_layout.addWidget(
            self._create_body_card(
                "BODY 2", "Mass 2", self.body2_temperature,
                self.body2_mass, self.body2_c,
            ),
            1,
        )
        page_layout.addLayout(controls_layout)

        self.body1_slider.valueChanged.connect(self.body1_temperature.setValue)
        self.body2_slider.valueChanged.connect(self.body2_temperature.setValue)
        self.body1_slider.valueChanged.connect(self.left_temperature_changed)
        self.body2_slider.valueChanged.connect(self.right_temperature_changed)
        self.body1_mass.valueChanged.connect(self._update_body_visuals)
        self.body2_mass.valueChanged.connect(self._update_body_visuals)
        self.body1_slider.setValue(200)
        self.body2_slider.setValue(0)
        self._update_body_visuals()

        self.body1_slider.setValue(0)
        self.body2_slider.setValue(0)

        self.left_temperature_changed(0)
        self.right_temperature_changed(0)

        self._update_body_visuals()


    def left_temperature_changed(self, value):
            red = int(value * 255 / 200)
            self.body1_label.setStyleSheet(f'background-color: rgb({red}, 0, 0);')

    def right_temperature_changed(self, value):
        red = int(value * 255 / 200)
        self.body2_label.setStyleSheet(f'background-color: rgb({red}, 0, 0);')

    def start_stop_button_method(self, checked):
        if checked:
            self.start_button.setText("Stop")
            self.body1= Body(self.body1_mass.value(), self.body1_c.value(), self.body1_temperature.value())
            self.body2= Body(self.body2_mass.value(), self.body2_c.value(), self.body2_temperature.value())
            self.counter = 0
            self.time_list = []
            self.body1_temperatures = []
            self.body2_temperatures = []
            self.timer.start(10)
        else:
            self.start_button.setText("Start")
            self.timer.stop()
            print(self.time_list)
            print(self.body1_temperatures)
            print(self.body2_temperatures)

    def timer_method(self):
        sigma = self.rod_conductivity.value()
        self.time_list.append(self.counter * self.dt)
        self.body1_temperatures.append(self.body1.temp)
        self.body2_temperatures.append(self.body2.temp)

        self.counter += 1

        I1 = sigma * (self.body2.temp - self.body1.temp)
        I2 = sigma * (self.body1.temp - self.body2.temp)

        Q1 = I1 * self.dt
        Q2 = I2 * self.dt

        T1 = self.body1.add_heat(Q1)
        T2 = self.body2.add_heat(Q2)

        self.body1_slider.setValue(int(T1))
        self.body1_temperature.setValue(T1)

        self.body2_slider.setValue(int(T2))
        self.body2_temperature.setValue(T2)



    def open_graphs(self) -> None:
        self.graph_window.show()

    def open_about(self):
        self.about_window.show()

    def _create_temperature_input(self, initial_value: float) -> QDoubleSpinBox:
        field = QDoubleSpinBox()
        field.setObjectName("temperatureDisplay")
        field.setRange(0, 200)
        field.setDecimals(1)
        field.setSuffix(" °C")
        field.setReadOnly(True)
        field.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.UpDownArrows)
        field.setValue(initial_value)
        return field

    def _create_property_input(
        self, suffix: str, initial_value: float
    ) -> QDoubleSpinBox:
        field = QDoubleSpinBox()
        field.setRange(0.01, 1_000_000)
        field.setDecimals(2)
        field.setSuffix(suffix)
        field.setValue(initial_value)
        return field

    def _create_body_card(
        self,
        title: str,
        mass_label: str,
        temperature: QDoubleSpinBox,
        mass: QDoubleSpinBox,
        specific_heat: QDoubleSpinBox,
    ) -> QFrame:
        card = QFrame()
        card.setObjectName("controlCard")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(12)

        heading = QLabel(title)
        heading.setObjectName("cardTitle")
        layout.addWidget(heading)

        form = QFormLayout()
        form.setVerticalSpacing(10)
        form.addRow("Temperature", temperature)
        form.addRow(mass_label, mass)
        form.addRow("Specific heat (c)", specific_heat)
        layout.addLayout(form)
        return card

    def _create_connection_card(self) -> QFrame:
        card = QFrame()
        card.setObjectName("controlCard")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(12)

        heading = QLabel("CONNECTING ROD")
        heading.setObjectName("cardTitle")
        layout.addWidget(heading)

        form = QFormLayout()
        self.rod_conductivity_label = QLabel("Conductivity")
        self.rod_conductivity_label.setObjectName("fieldLabel")
        form.addRow(self.rod_conductivity_label, self.rod_conductivity)
        layout.addLayout(form)

        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(8)
        buttons_layout.addWidget(self.start_button)
        buttons_layout.addWidget(self.graphs_button)
        buttons_layout.addWidget(self.about_button)
        layout.addLayout(buttons_layout)
        return card

    def _update_body_visuals(self, _value: float = 0.0) -> None:
        for mass_input, body_label in (
            (self.body1_mass, self.body1_label),
            (self.body2_mass, self.body2_label),
        ):
            scale = sqrt(mass_input.value() / 100)
            scale = min(1.7, max(0.55, scale))
            width = round(96 * scale)
            height = round(160 * scale)
            body_label.setFixedSize(width, height)




def main() -> None:
    app = QApplication([])
    window = HeatTransfer()
    window.show()
    app.exec()


if __name__ == "__main__":
    main()
