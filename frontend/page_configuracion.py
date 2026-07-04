import os
import sys
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QRadioButton,
    QLineEdit, QPushButton, QHBoxLayout, QFrame,
    QFileDialog, QButtonGroup
)
from PySide6.QtCore import Qt, Signal, QSettings


class PageConfiguracion(QWidget):
    theme_changed = Signal(str)

    def __init__(self):
        super().__init__()
        self._settings = QSettings("PagosAutomaticos", "PagosAutomaticos")
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 24, 32, 24)
        layout.setSpacing(24)

        title = QLabel("Configuración")
        title.setObjectName("pageTitle")
        layout.addWidget(title)

        # Theme card
        theme_card = QFrame()
        theme_card.setObjectName("settingsCard")
        tc_layout = QVBoxLayout(theme_card)
        tc_layout.setSpacing(12)

        theme_label = QLabel("Tema de la aplicación")
        theme_label.setObjectName("settingsLabel")
        tc_layout.addWidget(theme_label)

        theme_desc = QLabel("Selecciona el esquema de colores que prefieras")
        theme_desc.setObjectName("settingsDescription")
        tc_layout.addWidget(theme_desc)

        theme_group = QButtonGroup(self)
        current_theme = self._settings.value("theme", "light")

        self._radio_light = QRadioButton("Claro")
        self._radio_dark = QRadioButton("Oscuro")
        theme_group.addButton(self._radio_light)
        theme_group.addButton(self._radio_dark)

        if current_theme == "dark":
            self._radio_dark.setChecked(True)
        else:
            self._radio_light.setChecked(True)

        self._radio_light.toggled.connect(lambda checked: self._on_theme_toggle("light") if checked else None)
        self._radio_dark.toggled.connect(lambda checked: self._on_theme_toggle("dark") if checked else None)

        radio_row = QHBoxLayout()
        radio_row.addWidget(self._radio_light)
        radio_row.addWidget(self._radio_dark)
        radio_row.addStretch()
        tc_layout.addLayout(radio_row)

        layout.addWidget(theme_card)

        # Output folder card
        output_card = QFrame()
        output_card.setObjectName("settingsCard")
        oc_layout = QVBoxLayout(output_card)
        oc_layout.setSpacing(12)

        output_label = QLabel("Carpeta de salida")
        output_label.setObjectName("settingsLabel")
        oc_layout.addWidget(output_label)

        output_desc = QLabel("Carpeta donde se guardarán los archivos procesados")
        output_desc.setObjectName("settingsDescription")
        oc_layout.addWidget(output_desc)

        if getattr(sys, 'frozen', False):
            default_output = os.path.join(os.path.dirname(sys.executable), "data", "processed")
        else:
            default_output = os.path.join(
                os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                "data", "processed"
            )

        path_row = QHBoxLayout()
        self._output_path = QLineEdit()
        self._output_path.setText(self._settings.value("output_dir", default_output))
        self._output_path.textChanged.connect(self._on_path_changed)
        path_row.addWidget(self._output_path)

        btn_browse = QPushButton("Examinar")
        btn_browse.setObjectName("btnSecondary")
        btn_browse.setCursor(Qt.PointingHandCursor)
        btn_browse.clicked.connect(self._browse_folder)
        path_row.addWidget(btn_browse)

        oc_layout.addLayout(path_row)
        layout.addWidget(output_card)

        layout.addStretch()

    def _on_theme_toggle(self, theme):
        self._settings.setValue("theme", theme)
        self.theme_changed.emit(theme)

    def _browse_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Seleccionar carpeta de salida")
        if folder:
            self._output_path.setText(folder)

    def _on_path_changed(self, text):
        self._settings.setValue("output_dir", text)

    def get_output_dir(self):
        default = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            "data", "processed"
        )
        return self._settings.value("output_dir", default)
