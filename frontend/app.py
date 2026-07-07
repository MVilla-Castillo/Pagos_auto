import sys
import os


def get_base_path():
    if getattr(sys, 'frozen', False):
        return sys._MEIPASS
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


BASE_PATH = get_base_path()
sys.path.insert(0, BASE_PATH)

import io
from datetime import datetime
import pandas as pd

MESES = {
    1: "enero", 2: "febrero", 3: "marzo", 4: "abril",
    5: "mayo", 6: "junio", 7: "julio", 8: "agosto",
    9: "septiembre", 10: "octubre", 11: "noviembre", 12: "diciembre",
}
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QHBoxLayout,
    QVBoxLayout, QFrame, QPushButton, QLabel, QStackedWidget, QDialog
)
from PySide6.QtCore import Qt, QThread, Signal, QSettings
from PySide6.QtGui import QFont

from frontend.themes import LIGHT_QSS, DARK_QSS
from frontend.page_procesamiento import PageProcesamiento
from frontend.page_historial import PageHistorial
from frontend.page_configuracion import PageConfiguracion
from src.calculo import aplicar_calculo_horas, aplicar_calculo_alimentacion, aplicar_calculo_pagos
from src.load import exportar_resultado
from esquemas.columnas_fuente_verdad import RENOMBRAR_COLUMNAS
from frontend.dialogo_efectividad import DialogoEfectividad


class ProcessWorker(QThread):
    finished = Signal(str, int)
    error = Signal(str)

    def __init__(self, input_path, output_path, efectividad_por_monitor):
        super().__init__()
        self.input_path = input_path
        self.output_path = output_path
        self.efectividad_por_monitor = efectividad_por_monitor

    def run(self):
        try:
            old_stdout = sys.stdout
            sys.stdout = io.StringIO()

            ext = os.path.splitext(self.input_path)[1].lower()
            if ext == ".csv":
                df = pd.read_csv(self.input_path)
            else:
                df = pd.read_excel(self.input_path)

            df = df.rename(columns=RENOMBRAR_COLUMNAS)

            df = aplicar_calculo_horas(df, "Hora Salida", "Hora llegada")
            df = aplicar_calculo_alimentacion(
                df, "Hora Salida", "Hora llegada", "Formato Actividad"
            )
            df = aplicar_calculo_pagos(df, self.efectividad_por_monitor)
            exportar_resultado(df, self.output_path)

            sys.stdout = old_stdout
            self.finished.emit(self.output_path, len(df))
        except Exception as e:
            sys.stdout = old_stdout
            self.error.emit(str(e))


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Pagos Automáticos")
        self.setMinimumSize(950, 620)
        self.resize(1050, 700)

        self._settings = QSettings("PagosAutomaticos", "PagosAutomaticos")
        self._nav_buttons = []

        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Sidebar
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(220)
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(12, 0, 12, 20)
        sidebar_layout.setSpacing(4)

        app_title = QLabel("Pagos")
        app_title.setObjectName("appTitle")
        sidebar_layout.addWidget(app_title)

        app_subtitle = QLabel("Sistema de procesamiento")
        app_subtitle.setObjectName("appSubtitle")
        sidebar_layout.addWidget(app_subtitle)

        # Pages
        self._stack = QStackedWidget()

        self._page_process = PageProcesamiento()
        self._page_historial = PageHistorial()
        self._page_config = PageConfiguracion()

        self._stack.addWidget(self._page_process)
        self._stack.addWidget(self._page_historial)
        self._stack.addWidget(self._page_config)

        nav_items = [
            ("  \U0001F4C4  Procesamiento", 0),
            ("  \U0001F4CB  Historial", 1),
            ("  ⚙️  Configuración", 2),
        ]

        for label, index in nav_items:
            btn = QPushButton(label)
            btn.setCursor(Qt.PointingHandCursor)
            btn.clicked.connect(lambda _, i=index: self._switch_page(i))
            sidebar_layout.addWidget(btn)
            self._nav_buttons.append(btn)

        sidebar_layout.addStretch()

        main_layout.addWidget(sidebar)
        main_layout.addWidget(self._stack)

        # Wire signals
        self._page_process.process_requested.connect(self._start_processing)
        self._page_config.theme_changed.connect(self._apply_theme)

        # Initial state
        self._switch_page(0)
        theme = self._settings.value("theme", "light")
        self._apply_theme(theme)

    def _switch_page(self, index):
        self._stack.setCurrentIndex(index)
        for i, btn in enumerate(self._nav_buttons):
            btn.setProperty("active", i == index)
            btn.style().unpolish(btn)
            btn.style().polish(btn)

    def _apply_theme(self, theme):
        qss = DARK_QSS if theme == "dark" else LIGHT_QSS
        QApplication.instance().setStyleSheet(qss)

    def _start_processing(self, input_path):
        try:
            ext = os.path.splitext(input_path)[1].lower()
            if ext == ".csv":
                df_preview = pd.read_csv(input_path, usecols=['Monitor'])
            else:
                df_preview = pd.read_excel(input_path, usecols=['Monitor'])
            monitores = df_preview['Monitor'].dropna().unique().tolist()
        except Exception:
            monitores = []

        if monitores:
            dialogo = DialogoEfectividad(monitores, parent=self)
            if dialogo.exec() != QDialog.Accepted:
                self._page_process._btn_process.setEnabled(True)
                self._page_process._progress.setVisible(False)
                return
            efectividad = dialogo.get_efectividad()
        else:
            efectividad = {}

        output_dir = self._page_config.get_output_dir()
        os.makedirs(output_dir, exist_ok=True)

        now = datetime.now()
        mes = MESES[now.month]
        base_name = f"procesado_{now.day:02d}_{mes}_{now.strftime('%y')}"
        output_path = os.path.join(output_dir, f"{base_name}.xlsx")

        counter = 1
        while os.path.exists(output_path):
            try:
                with open(output_path, "a"):
                    break
            except PermissionError:
                output_path = os.path.join(output_dir, f"{base_name}({counter}).xlsx")
                counter += 1

        self._worker = ProcessWorker(input_path, output_path, efectividad)
        self._worker.finished.connect(self._on_finished)
        self._worker.error.connect(self._on_error)
        self._worker.start()

    def _on_finished(self, output_path, row_count):
        self._page_process.on_process_finished(output_path, row_count)
        self._page_historial.agregar(
            self._worker.input_path, output_path, row_count
        )

    def _on_error(self, error_msg):
        self._page_process.on_process_error(error_msg)
        self._page_historial.agregar(
            self._worker.input_path, "", 0, status=f"Error: {error_msg}"
        )


def main():
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 10))
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
