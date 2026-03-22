import math
import sys

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)


class HomePage(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout()

        title = QLabel("PyQt6 ????")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 20px; font-weight: bold;")

        desc = QLabel("??????????????")
        desc.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addStretch()
        layout.addWidget(title)
        layout.addWidget(desc)
        layout.addStretch()
        self.setLayout(layout)


class CalcPage(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout()

        self.input_box = QLineEdit()
        self.input_box.setPlaceholderText("??????? 25")

        btn = QPushButton("?????")
        btn.clicked.connect(self.handle_sqrt)

        self.result = QLabel("????????")
        self.result.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(QLabel("????"))
        layout.addWidget(self.input_box)
        layout.addWidget(btn)
        layout.addWidget(self.result)
        layout.addStretch()
        self.setLayout(layout)

    def handle_sqrt(self) -> None:
        text = self.input_box.text().strip()
        if not text:
            self.result.setText("??????")
            return

        try:
            value = float(text)
            if value < 0:
                self.result.setText("??????")
                return
            self.result.setText(f"sqrt({value}) = {math.sqrt(value):.4f}")
        except ValueError:
            self.result.setText("???????")


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("PyQt6 App Starter")
        self.resize(900, 540)

        root = QWidget()
        self.setCentralWidget(root)

        outer = QHBoxLayout()
        root.setLayout(outer)

        nav = QVBoxLayout()
        home_btn = QPushButton("??")
        calc_btn = QPushButton("???")
        nav.addWidget(home_btn)
        nav.addWidget(calc_btn)
        nav.addStretch()

        nav_container = QWidget()
        nav_container.setLayout(nav)
        nav_container.setFixedWidth(160)

        self.pages = QStackedWidget()
        self.home_page = HomePage()
        self.calc_page = CalcPage()
        self.pages.addWidget(self.home_page)
        self.pages.addWidget(self.calc_page)

        home_btn.clicked.connect(lambda: self.pages.setCurrentWidget(self.home_page))
        calc_btn.clicked.connect(lambda: self.pages.setCurrentWidget(self.calc_page))

        outer.addWidget(nav_container)
        outer.addWidget(self.pages)


def run_app() -> None:
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
