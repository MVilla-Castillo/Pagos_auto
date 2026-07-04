import os
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFileDialog, QProgressBar, QFrame, QSizePolicy
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QDesktopServices
from PySide6.QtCore import QUrl


class PageProcesamiento(QWidget):
    process_requested = Signal(str)

    def __init__(self):
        super().__init__()
        self._selected_file = None
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 24, 32, 24)
        layout.setSpacing(20)

        title = QLabel("Procesamiento")
        title.setObjectName("pageTitle")
        layout.addWidget(title)

        # Drop zone
        self._drop_zone = QFrame()
        self._drop_zone.setObjectName("dropZone")
        self._drop_zone.setAcceptDrops(True)
        self._drop_zone.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self._drop_zone.dragEnterEvent = self._drag_enter
        self._drop_zone.dragLeaveEvent = self._drag_leave
        self._drop_zone.dropEvent = self._drop

        drop_layout = QVBoxLayout(self._drop_zone)
        drop_layout.setAlignment(Qt.AlignCenter)
        drop_layout.setSpacing(8)

        icon = QLabel("\U0001F4C2")
        icon.setObjectName("dropIcon")
        icon.setAlignment(Qt.AlignCenter)
        drop_layout.addWidget(icon)

        text = QLabel("Arrastra tu archivo aquí")
        text.setObjectName("dropText")
        text.setAlignment(Qt.AlignCenter)
        drop_layout.addWidget(text)

        hint = QLabel("Formatos aceptados: .csv, .xlsx")
        hint.setObjectName("dropHint")
        hint.setAlignment(Qt.AlignCenter)
        drop_layout.addWidget(hint)

        layout.addWidget(self._drop_zone)

        # File picker button
        btn_row = QHBoxLayout()
        btn_row.setAlignment(Qt.AlignCenter)

        btn_select = QPushButton("Seleccionar archivo")
        btn_select.setObjectName("btnSecondary")
        btn_select.setCursor(Qt.PointingHandCursor)
        btn_select.clicked.connect(self._pick_file)
        btn_row.addWidget(btn_select)

        layout.addLayout(btn_row)

        # File info (hidden until file selected)
        self._file_info = QFrame()
        self._file_info.setObjectName("fileInfo")
        self._file_info.setVisible(False)
        fi_layout = QHBoxLayout(self._file_info)

        self._file_name_label = QLabel()
        self._file_name_label.setObjectName("fileName")
        fi_layout.addWidget(self._file_name_label)

        fi_layout.addStretch()

        self._file_detail_label = QLabel()
        self._file_detail_label.setObjectName("fileDetail")
        fi_layout.addWidget(self._file_detail_label)

        layout.addWidget(self._file_info)

        # Process button
        self._btn_process = QPushButton("Procesar")
        self._btn_process.setObjectName("btnPrimary")
        self._btn_process.setCursor(Qt.PointingHandCursor)
        self._btn_process.setVisible(False)
        self._btn_process.clicked.connect(self._on_process)
        layout.addWidget(self._btn_process, alignment=Qt.AlignCenter)

        # Progress bar (hidden)
        self._progress = QProgressBar()
        self._progress.setRange(0, 0)
        self._progress.setVisible(False)
        layout.addWidget(self._progress)

        # Success banner (hidden)
        self._success_banner = QFrame()
        self._success_banner.setObjectName("successBanner")
        self._success_banner.setVisible(False)
        sb_layout = QVBoxLayout(self._success_banner)

        self._success_text = QLabel()
        self._success_text.setObjectName("successText")
        sb_layout.addWidget(self._success_text)

        self._success_detail = QLabel()
        self._success_detail.setObjectName("successDetail")
        sb_layout.addWidget(self._success_detail)

        sb_btns = QHBoxLayout()
        self._btn_open_file = QPushButton("Abrir archivo")
        self._btn_open_file.setObjectName("btnPrimary")
        self._btn_open_file.setCursor(Qt.PointingHandCursor)
        self._btn_open_file.clicked.connect(self._open_output_file)
        sb_btns.addWidget(self._btn_open_file)

        self._btn_open_folder = QPushButton("Abrir carpeta")
        self._btn_open_folder.setObjectName("btnSecondary")
        self._btn_open_folder.setCursor(Qt.PointingHandCursor)
        self._btn_open_folder.clicked.connect(self._open_output_folder)
        sb_btns.addWidget(self._btn_open_folder)

        sb_btns.addStretch()
        sb_layout.addLayout(sb_btns)
        layout.addWidget(self._success_banner)

        # Error banner (hidden)
        self._error_banner = QFrame()
        self._error_banner.setObjectName("errorBanner")
        self._error_banner.setVisible(False)
        eb_layout = QVBoxLayout(self._error_banner)

        self._error_text = QLabel()
        self._error_text.setObjectName("errorText")
        self._error_text.setWordWrap(True)
        eb_layout.addWidget(self._error_text)

        layout.addWidget(self._error_banner)

        layout.addStretch()

    def _pick_file(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Seleccionar archivo",
            "", "Archivos soportados (*.csv *.xlsx);;CSV (*.csv);;Excel (*.xlsx)"
        )
        if path:
            self._set_file(path)

    def _set_file(self, path):
        self._selected_file = path
        name = os.path.basename(path)
        size_kb = os.path.getsize(path) / 1024
        self._file_name_label.setText(name)
        self._file_detail_label.setText(f"{size_kb:.1f} KB")
        self._file_info.setVisible(True)
        self._btn_process.setVisible(True)
        self._success_banner.setVisible(False)
        self._error_banner.setVisible(False)

    def _on_process(self):
        if self._selected_file:
            self._btn_process.setEnabled(False)
            self._progress.setVisible(True)
            self._success_banner.setVisible(False)
            self._error_banner.setVisible(False)
            self.process_requested.emit(self._selected_file)

    def on_process_finished(self, output_path, row_count):
        self._progress.setVisible(False)
        self._btn_process.setEnabled(True)
        self._output_path = output_path
        self._success_text.setText(f"Archivo procesado exitosamente")
        self._success_detail.setText(f"{row_count} filas procesadas — {os.path.basename(output_path)}")
        self._success_banner.setVisible(True)

    def on_process_error(self, error_msg):
        self._progress.setVisible(False)
        self._btn_process.setEnabled(True)
        self._error_text.setText(f"Error: {error_msg}")
        self._error_banner.setVisible(True)

    def _open_output_file(self):
        if hasattr(self, '_output_path'):
            QDesktopServices.openUrl(QUrl.fromLocalFile(self._output_path))

    def _open_output_folder(self):
        if hasattr(self, '_output_path'):
            folder = os.path.dirname(self._output_path)
            QDesktopServices.openUrl(QUrl.fromLocalFile(folder))

    # Drag and drop handlers
    def _drag_enter(self, event):
        if event.mimeData().hasUrls():
            urls = event.mimeData().urls()
            if any(u.toLocalFile().lower().endswith(('.csv', '.xlsx')) for u in urls):
                event.acceptProposedAction()
                self._drop_zone.setProperty("dragOver", True)
                self._drop_zone.style().unpolish(self._drop_zone)
                self._drop_zone.style().polish(self._drop_zone)

    def _drag_leave(self, event):
        self._drop_zone.setProperty("dragOver", False)
        self._drop_zone.style().unpolish(self._drop_zone)
        self._drop_zone.style().polish(self._drop_zone)

    def _drop(self, event):
        self._drop_zone.setProperty("dragOver", False)
        self._drop_zone.style().unpolish(self._drop_zone)
        self._drop_zone.style().polish(self._drop_zone)

        urls = event.mimeData().urls()
        for url in urls:
            path = url.toLocalFile()
            if path.lower().endswith(('.csv', '.xlsx')):
                self._set_file(path)
                break
