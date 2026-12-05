from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class About_window(QWidget):
    def __init__(self):
        super().__init__()
        self.setObjectName("aboutWindow")
        self.setWindowTitle("About")
        self.resize(620, 560)
        self.setMinimumSize(560, 500)
        self.setStyleSheet(
            """
            QWidget#aboutWindow {
                background-color: #f1f5f9;
                color: #172033;
                font-family: "Segoe UI";
                font-size: 14px;
            }
            QLabel#aboutTitle {
                color: #0f172a;
                font-size: 28px;
                font-weight: 700;
            }
            QLabel#developer {
                color: #334155;
                font-size: 16px;
                font-weight: 600;
            }
            QLabel#affiliation, QLabel#description {
                color: #475569;
            }
            QFrame#illustrationPanel {
                background-color: #ffffff;
                border: 1px solid #e2e8f0;
                border-radius: 16px;
            }
            QLabel#hotBody {
                background-color: #fb7185;
                border: 1px solid #f43f5e;
                border-radius: 14px;
                color: #ffffff;
                font-weight: 700;
            }
            QLabel#coolBody {
                background-color: #38bdf8;
                border: 1px solid #0ea5e9;
                border-radius: 14px;
                color: #ffffff;
                font-weight: 700;
            }
            QFrame#connectingRod {
                background-color: #64748b;
                border: none;
                border-radius: 4px;
            }
            QLabel#heatFlow {
                color: #64748b;
                font-size: 12px;
                font-weight: 600;
            }
            QLabel#githubLink {
                color: #2563eb;
                font-weight: 600;
            }
            QPushButton {
                background-color: #e2e8f0;
                border: none;
                border-radius: 8px;
                color: #334155;
                font-weight: 600;
                min-width: 82px;
                min-height: 36px;
            }
            QPushButton:hover {
                background-color: #cbd5e1;
            }
            """
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 28, 32, 28)
        layout.setSpacing(14)

        title = QLabel("Heat Transfer Simulation")
        title.setObjectName("aboutTitle")
        layout.addWidget(title)

        developer = QLabel("Eilon Tshouva")
        developer.setObjectName("developer")
        layout.addWidget(developer)

        affiliation = QLabel("Mechanical Engineering – Afeka College")
        affiliation.setObjectName("affiliation")
        layout.addWidget(affiliation)

        illustration_panel = QFrame()
        illustration_panel.setObjectName("illustrationPanel")
        illustration_layout = QHBoxLayout(illustration_panel)
        illustration_layout.setContentsMargins(20, 18, 20, 18)
        illustration_layout.setSpacing(14)

        hot_body = QLabel("HOT\nBODY")
        hot_body.setObjectName("hotBody")
        hot_body.setAlignment(Qt.AlignmentFlag.AlignCenter)
        hot_body.setFixedSize(112, 82)
        illustration_layout.addWidget(hot_body)

        transfer_layout = QVBoxLayout()
        transfer_layout.setSpacing(8)
        heat_flow = QLabel("HEAT FLOW")
        heat_flow.setObjectName("heatFlow")
        heat_flow.setAlignment(Qt.AlignmentFlag.AlignCenter)
        transfer_layout.addWidget(heat_flow)

        rod = QFrame()
        rod.setObjectName("connectingRod")
        rod.setFixedHeight(10)
        transfer_layout.addWidget(rod)
        illustration_layout.addLayout(transfer_layout, 1)

        cool_body = QLabel("COOL\nBODY")
        cool_body.setObjectName("coolBody")
        cool_body.setAlignment(Qt.AlignmentFlag.AlignCenter)
        cool_body.setFixedSize(112, 82)
        illustration_layout.addWidget(cool_body)
        layout.addWidget(illustration_panel)

        description = QLabel(
            "Explore how heat transfers between two bodies connected by a "
            "conducting rod. Adjust their temperatures and material properties "
            "to observe thermal exchange over time."
        )
        description.setObjectName("description")
        description.setWordWrap(True)
        layout.addWidget(description)

        repository_link = QLabel(
            '<a href="https://github.com/eylont24-del/HeatConduction">'
            "View project on GitHub</a>"
        )
        repository_link.setObjectName("githubLink")
        repository_link.setOpenExternalLinks(True)
        layout.addWidget(repository_link)

        layout.addStretch()

        close_button = QPushButton("Close")
        close_button.clicked.connect(self.close)
        layout.addWidget(close_button, alignment=Qt.AlignmentFlag.AlignRight)


if __name__ == "__main__":
    app = QApplication([])
    window = About_window()
    window.show()
    app.exec()
