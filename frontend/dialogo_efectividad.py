from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QLabel, QCheckBox,
    QDialogButtonBox, QScrollArea, QWidget, QFrame
)
from PySide6.QtCore import Qt


class DialogoEfectividad(QDialog):
    def __init__(self, monitores, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Bono de efectividad")
        self.setMinimumWidth(400)

        layout = QVBoxLayout(self)
        layout.setSpacing(12)

        texto = QLabel("Selecciona los monitores con efectividad >= 70%:")
        texto.setWordWrap(True)
        layout.addWidget(texto)

        separator = QFrame()
        separator.setFrameShape(QFrame.HLine)
        layout.addWidget(separator)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll_widget = QWidget()
        scroll_layout = QVBoxLayout(scroll_widget)
        scroll_layout.setSpacing(8)

        self._checkboxes = {}
        for monitor in sorted(monitores):
            cb = QCheckBox(monitor)
            cb.setCursor(Qt.PointingHandCursor)
            scroll_layout.addWidget(cb)
            self._checkboxes[monitor] = cb

        scroll_layout.addStretch()
        scroll.setWidget(scroll_widget)
        layout.addWidget(scroll)

        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

    def get_efectividad(self):
        return {nombre: cb.isChecked() for nombre, cb in self._checkboxes.items()}
