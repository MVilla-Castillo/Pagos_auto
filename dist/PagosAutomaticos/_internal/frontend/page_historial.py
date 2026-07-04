import json
import os
import sys
from datetime import datetime
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QTableWidget,
    QTableWidgetItem, QHeaderView, QPushButton, QHBoxLayout
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QDesktopServices
from PySide6.QtCore import QUrl


def _get_data_dir():
    if getattr(sys, 'frozen', False):
        return os.path.join(os.path.dirname(sys.executable), "data")
    return os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data"
    )


HISTORIAL_PATH = os.path.join(_get_data_dir(), "historial.json")


class PageHistorial(QWidget):
    def __init__(self):
        super().__init__()
        self._setup_ui()
        self._load()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 24, 32, 24)
        layout.setSpacing(16)

        header = QHBoxLayout()
        title = QLabel("Historial")
        title.setObjectName("pageTitle")
        header.addWidget(title)
        header.addStretch()

        btn_clear = QPushButton("Limpiar historial")
        btn_clear.setObjectName("btnSecondary")
        btn_clear.setCursor(Qt.PointingHandCursor)
        btn_clear.clicked.connect(self._clear)
        header.addWidget(btn_clear)

        layout.addLayout(header)

        self._table = QTableWidget()
        self._table.setColumnCount(4)
        self._table.setHorizontalHeaderLabels(["Fecha", "Archivo", "Filas", "Estado"])
        self._table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self._table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self._table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeToContents)
        self._table.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeToContents)
        self._table.verticalHeader().setVisible(False)
        self._table.setSelectionBehavior(QTableWidget.SelectRows)
        self._table.setEditTriggers(QTableWidget.NoEditTriggers)
        self._table.doubleClicked.connect(self._on_double_click)
        layout.addWidget(self._table)

        self._empty_label = QLabel("No hay archivos procesados aún")
        self._empty_label.setObjectName("dropText")
        self._empty_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self._empty_label)

    def _load(self):
        entries = self._read_file()
        self._table.setRowCount(len(entries))
        self._empty_label.setVisible(len(entries) == 0)
        self._table.setVisible(len(entries) > 0)

        for i, entry in enumerate(reversed(entries)):
            self._table.setItem(i, 0, QTableWidgetItem(entry.get("timestamp", "")))
            self._table.setItem(i, 1, QTableWidgetItem(entry.get("input_file", "")))
            self._table.setItem(i, 2, QTableWidgetItem(str(entry.get("row_count", ""))))
            self._table.setItem(i, 3, QTableWidgetItem(entry.get("status", "")))
            # Store output path in first column's data
            item = self._table.item(i, 0)
            if item:
                item.setData(Qt.UserRole, entry.get("output_file", ""))

    def agregar(self, input_file, output_file, row_count, status="OK"):
        entries = self._read_file()
        entries.append({
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "input_file": os.path.basename(input_file),
            "output_file": output_file,
            "row_count": row_count,
            "status": status,
        })
        self._write_file(entries)
        self._load()

    def _read_file(self):
        if not os.path.exists(HISTORIAL_PATH):
            return []
        try:
            with open(HISTORIAL_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []

    def _write_file(self, entries):
        os.makedirs(os.path.dirname(HISTORIAL_PATH), exist_ok=True)
        with open(HISTORIAL_PATH, "w", encoding="utf-8") as f:
            json.dump(entries, f, ensure_ascii=False, indent=2)

    def _clear(self):
        self._write_file([])
        self._load()

    def _on_double_click(self, index):
        item = self._table.item(index.row(), 0)
        if item:
            output_path = item.data(Qt.UserRole)
            if output_path and os.path.exists(output_path):
                QDesktopServices.openUrl(QUrl.fromLocalFile(output_path))
