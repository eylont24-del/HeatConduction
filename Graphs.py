from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from PySide6.QtWidgets import QHBoxLayout, QPushButton, QVBoxLayout, QWidget ,QApplication


class Graphs(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Graph Window")
        self.resize(800, 600)
        self.setStyleSheet(
            """
            QWidget {
                background-color: #f1f5f9;
                color: #172033;
                font-family: "Segoe UI";
                font-size: 14px;
            }
            QPushButton {
                background-color: #2563eb;
                border: none;
                border-radius: 8px;
                color: #ffffff;
                font-weight: 600;
                min-width: 100px;
                padding: 9px 14px;
            }
            QPushButton:hover {
                background-color: #1d4ed8;
            }
            """
        )

        self.figure = Figure()
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.axes = self.figure.add_subplot(111)
        self.axes.set_xlabel("Times (S)")
        self.axes.set_ylabel("Temperture (C)")
        self.axes.grid(True, linestyle="--", alpha=0.35)
        self.figure.tight_layout()

        self.draw_button = QPushButton("Draw")
        self.clear_button = QPushButton("Clear")
        self.export_button = QPushButton("Export CVS")

        buttons_layout = QHBoxLayout()
        buttons_layout.addStretch()
        buttons_layout.addWidget(self.draw_button)
        buttons_layout.addWidget(self.clear_button)
        buttons_layout.addWidget(self.export_button)
        buttons_layout.addStretch()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(16)
        layout.addWidget(self.canvas, 1)
        layout.addLayout(buttons_layout)

        self.canvas.draw()


if __name__ == '__main__':
    app = QApplication([])
    window = Graphs()
    window.show()
    app.exec()

