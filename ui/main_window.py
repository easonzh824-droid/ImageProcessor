from PIL.ImageQt import ImageQt
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import (
    QFileDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from business.image_service import ImageService


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("PyQt6 Image Processor")
        self.resize(1100, 700)

        self.service = ImageService()

        root = QWidget()
        self.setCentralWidget(root)

        layout = QHBoxLayout(root)

        panel = self._build_control_panel()
        layout.addWidget(panel)

        self.image_label = QLabel("No image loaded")
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.image_label.setMinimumSize(640, 480)
        self.image_label.setStyleSheet("border: 1px solid #999; background: #f8f8f8;")
        layout.addWidget(self.image_label, stretch=1)

    def _build_control_panel(self) -> QWidget:
        panel = QWidget()
        panel.setFixedWidth(300)
        vbox = QVBoxLayout(panel)

        load_btn = QPushButton("Load Image")
        load_btn.clicked.connect(self.load_image)

        save_btn = QPushButton("Save Image")
        save_btn.clicked.connect(self.save_image)

        form = QFormLayout()

        self.rotate_input = QLineEdit("90")
        form.addRow("Rotate Angle", self.rotate_input)

        rotate_btn = QPushButton("Rotate")
        rotate_btn.clicked.connect(self.rotate_image)

        self.scale_input = QLineEdit("1.2")
        form.addRow("Scale Factor", self.scale_input)

        scale_btn = QPushButton("Scale")
        scale_btn.clicked.connect(self.scale_image)

        vbox.addWidget(load_btn)
        vbox.addWidget(save_btn)
        vbox.addSpacing(12)
        vbox.addLayout(form)
        vbox.addWidget(rotate_btn)
        vbox.addWidget(scale_btn)
        vbox.addStretch()

        return panel

    def load_image(self) -> None:
        path, _ = QFileDialog.getOpenFileName(
            self,
            "Open Image",
            "images",
            "Images (*.png *.jpg *.jpeg *.bmp *.webp)",
        )
        if not path:
            return

        try:
            image = self.service.load(path)
            self._show_image(image)
        except Exception as exc:  # pragma: no cover - UI error display
            self._show_error(str(exc))

    def rotate_image(self) -> None:
        try:
            angle = float(self.rotate_input.text().strip())
            image = self.service.rotate(angle)
            self._show_image(image)
        except ValueError as exc:
            self._show_error(str(exc))

    def scale_image(self) -> None:
        try:
            factor = float(self.scale_input.text().strip())
            image = self.service.scale(factor)
            self._show_image(image)
        except ValueError as exc:
            self._show_error(str(exc))

    def save_image(self) -> None:
        path, _ = QFileDialog.getSaveFileName(
            self,
            "Save Image",
            "images/output.png",
            "PNG (*.png);;JPEG (*.jpg *.jpeg);;BMP (*.bmp);;WEBP (*.webp)",
        )
        if not path:
            return

        try:
            self.service.save(path)
        except ValueError as exc:
            self._show_error(str(exc))

    def _show_image(self, pil_image) -> None:
        qt_image = ImageQt(pil_image)
        pixmap = QPixmap.fromImage(qt_image)
        scaled = pixmap.scaled(
            self.image_label.size(),
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation,
        )
        self.image_label.setPixmap(scaled)

    def resizeEvent(self, event) -> None:  # noqa: N802
        super().resizeEvent(event)
        if self.service.state.image is not None:
            self._show_image(self.service.state.image)

    def _show_error(self, message: str) -> None:
        QMessageBox.critical(self, "Error", message)
