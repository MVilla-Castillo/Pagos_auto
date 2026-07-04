LIGHT_QSS = """
QMainWindow {
    background-color: #FAFBFC;
}

/* Sidebar */
#sidebar {
    background-color: #EDE7F6;
    border-right: 1px solid #D1C4E9;
}

#sidebar QPushButton {
    background-color: transparent;
    color: #4A4A6A;
    border: none;
    border-radius: 8px;
    padding: 12px 16px;
    text-align: left;
    font-size: 14px;
    font-weight: 500;
}

#sidebar QPushButton:hover {
    background-color: #D1C4E9;
}

#sidebar QPushButton[active="true"] {
    background-color: #B39DDB;
    color: #FFFFFF;
    font-weight: 600;
}

#appTitle {
    color: #4A4A6A;
    font-size: 18px;
    font-weight: 700;
    padding: 20px 16px 10px 16px;
}

#appSubtitle {
    color: #7E7E9A;
    font-size: 11px;
    padding: 0px 16px 20px 16px;
}

/* Pages */
QStackedWidget {
    background-color: #FAFBFC;
}

#pageTitle {
    color: #3C3C5A;
    font-size: 22px;
    font-weight: 700;
    padding: 8px 0px;
}

/* Drop zone */
#dropZone {
    background-color: #F3F0FA;
    border: 2px dashed #B39DDB;
    border-radius: 16px;
    min-height: 200px;
}

#dropZone:hover {
    background-color: #EDE7F6;
    border-color: #9575CD;
}

#dropZone[dragOver="true"] {
    background-color: #E8DEF8;
    border-color: #7E57C2;
    border-width: 3px;
}

#dropIcon {
    color: #9575CD;
    font-size: 48px;
}

#dropText {
    color: #7E7E9A;
    font-size: 14px;
}

#dropHint {
    color: #A0A0B8;
    font-size: 12px;
}

/* Buttons */
QPushButton#btnPrimary {
    background-color: #9575CD;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 10px 24px;
    font-size: 14px;
    font-weight: 600;
}

QPushButton#btnPrimary:hover {
    background-color: #7E57C2;
}

QPushButton#btnPrimary:disabled {
    background-color: #D1C4E9;
    color: #FAFBFC;
}

QPushButton#btnSecondary {
    background-color: transparent;
    color: #7E57C2;
    border: 2px solid #B39DDB;
    border-radius: 8px;
    padding: 10px 24px;
    font-size: 14px;
    font-weight: 600;
}

QPushButton#btnSecondary:hover {
    background-color: #F3F0FA;
}

/* Success banner */
#successBanner {
    background-color: #E8F5E9;
    border: 1px solid #A5D6A7;
    border-radius: 12px;
    padding: 16px;
}

#successText {
    color: #2E7D32;
    font-size: 14px;
    font-weight: 600;
}

#successDetail {
    color: #4CAF50;
    font-size: 12px;
}

/* Error banner */
#errorBanner {
    background-color: #FFEBEE;
    border: 1px solid #EF9A9A;
    border-radius: 12px;
    padding: 16px;
}

#errorText {
    color: #C62828;
    font-size: 14px;
    font-weight: 600;
}

/* Progress bar */
QProgressBar {
    background-color: #EDE7F6;
    border: none;
    border-radius: 6px;
    height: 12px;
    text-align: center;
    font-size: 0px;
}

QProgressBar::chunk {
    background-color: #9575CD;
    border-radius: 6px;
}

/* Table (historial) */
QTableWidget {
    background-color: #FFFFFF;
    border: 1px solid #E0E0E0;
    border-radius: 8px;
    gridline-color: #F0F0F0;
    font-size: 13px;
}

QTableWidget::item {
    padding: 8px;
    color: #3C3C5A;
}

QTableWidget::item:selected {
    background-color: #EDE7F6;
    color: #3C3C5A;
}

QHeaderView::section {
    background-color: #F3F0FA;
    color: #4A4A6A;
    border: none;
    border-bottom: 2px solid #D1C4E9;
    padding: 10px 8px;
    font-weight: 600;
    font-size: 13px;
}

/* Settings */
QRadioButton {
    color: #4A4A6A;
    font-size: 14px;
    spacing: 8px;
}

QRadioButton::indicator {
    width: 18px;
    height: 18px;
}

QLineEdit {
    background-color: #FFFFFF;
    border: 1px solid #D1C4E9;
    border-radius: 8px;
    padding: 10px 12px;
    font-size: 14px;
    color: #3C3C5A;
}

QLineEdit:focus {
    border-color: #9575CD;
}

QLabel#settingsLabel {
    color: #4A4A6A;
    font-size: 14px;
    font-weight: 600;
}

QLabel#settingsDescription {
    color: #7E7E9A;
    font-size: 12px;
}

#settingsCard {
    background-color: #FFFFFF;
    border: 1px solid #E8E0F0;
    border-radius: 12px;
    padding: 20px;
}

/* File info */
#fileInfo {
    background-color: #F3F0FA;
    border: 1px solid #D1C4E9;
    border-radius: 8px;
    padding: 12px;
}

#fileName {
    color: #4A4A6A;
    font-size: 14px;
    font-weight: 600;
}

#fileDetail {
    color: #7E7E9A;
    font-size: 12px;
}
"""

DARK_QSS = """
QMainWindow {
    background-color: #1E1E2E;
}

/* Sidebar */
#sidebar {
    background-color: #2A2440;
    border-right: 1px solid #3D3555;
}

#sidebar QPushButton {
    background-color: transparent;
    color: #B8B8D0;
    border: none;
    border-radius: 8px;
    padding: 12px 16px;
    text-align: left;
    font-size: 14px;
    font-weight: 500;
}

#sidebar QPushButton:hover {
    background-color: #3D3555;
}

#sidebar QPushButton[active="true"] {
    background-color: #4A6FA5;
    color: #FFFFFF;
    font-weight: 600;
}

#appTitle {
    color: #E0E0F0;
    font-size: 18px;
    font-weight: 700;
    padding: 20px 16px 10px 16px;
}

#appSubtitle {
    color: #7E7E9A;
    font-size: 11px;
    padding: 0px 16px 20px 16px;
}

/* Pages */
QStackedWidget {
    background-color: #1E1E2E;
}

#pageTitle {
    color: #E0E0F0;
    font-size: 22px;
    font-weight: 700;
    padding: 8px 0px;
}

/* Drop zone */
#dropZone {
    background-color: #262638;
    border: 2px dashed #4A6FA5;
    border-radius: 16px;
    min-height: 200px;
}

#dropZone:hover {
    background-color: #2E2E42;
    border-color: #5A8AC0;
}

#dropZone[dragOver="true"] {
    background-color: #343450;
    border-color: #6A9AD0;
    border-width: 3px;
}

#dropIcon {
    color: #4A6FA5;
    font-size: 48px;
}

#dropText {
    color: #B8B8D0;
    font-size: 14px;
}

#dropHint {
    color: #7E7E9A;
    font-size: 12px;
}

/* Buttons */
QPushButton#btnPrimary {
    background-color: #4A6FA5;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 10px 24px;
    font-size: 14px;
    font-weight: 600;
}

QPushButton#btnPrimary:hover {
    background-color: #5A8AC0;
}

QPushButton#btnPrimary:disabled {
    background-color: #3D3555;
    color: #7E7E9A;
}

QPushButton#btnSecondary {
    background-color: transparent;
    color: #5A8AC0;
    border: 2px solid #4A6FA5;
    border-radius: 8px;
    padding: 10px 24px;
    font-size: 14px;
    font-weight: 600;
}

QPushButton#btnSecondary:hover {
    background-color: #2E2E42;
}

/* Success banner */
#successBanner {
    background-color: #1B3A2A;
    border: 1px solid #2E7D6F;
    border-radius: 12px;
    padding: 16px;
}

#successText {
    color: #81C784;
    font-size: 14px;
    font-weight: 600;
}

#successDetail {
    color: #4CAF50;
    font-size: 12px;
}

/* Error banner */
#errorBanner {
    background-color: #3E1A1A;
    border: 1px solid #C62828;
    border-radius: 12px;
    padding: 16px;
}

#errorText {
    color: #EF9A9A;
    font-size: 14px;
    font-weight: 600;
}

/* Progress bar */
QProgressBar {
    background-color: #2A2440;
    border: none;
    border-radius: 6px;
    height: 12px;
    text-align: center;
    font-size: 0px;
}

QProgressBar::chunk {
    background-color: #4A6FA5;
    border-radius: 6px;
}

/* Table (historial) */
QTableWidget {
    background-color: #262638;
    border: 1px solid #3D3555;
    border-radius: 8px;
    gridline-color: #3D3555;
    font-size: 13px;
    color: #E0E0F0;
}

QTableWidget::item {
    padding: 8px;
    color: #E0E0F0;
}

QTableWidget::item:selected {
    background-color: #3D3555;
    color: #E0E0F0;
}

QHeaderView::section {
    background-color: #2A2440;
    color: #B8B8D0;
    border: none;
    border-bottom: 2px solid #4A6FA5;
    padding: 10px 8px;
    font-weight: 600;
    font-size: 13px;
}

/* Settings */
QRadioButton {
    color: #B8B8D0;
    font-size: 14px;
    spacing: 8px;
}

QRadioButton::indicator {
    width: 18px;
    height: 18px;
}

QLineEdit {
    background-color: #262638;
    border: 1px solid #3D3555;
    border-radius: 8px;
    padding: 10px 12px;
    font-size: 14px;
    color: #E0E0F0;
}

QLineEdit:focus {
    border-color: #4A6FA5;
}

QLabel#settingsLabel {
    color: #E0E0F0;
    font-size: 14px;
    font-weight: 600;
}

QLabel#settingsDescription {
    color: #7E7E9A;
    font-size: 12px;
}

#settingsCard {
    background-color: #262638;
    border: 1px solid #3D3555;
    border-radius: 12px;
    padding: 20px;
}

/* File info */
#fileInfo {
    background-color: #262638;
    border: 1px solid #3D3555;
    border-radius: 8px;
    padding: 12px;
}

#fileName {
    color: #E0E0F0;
    font-size: 14px;
    font-weight: 600;
}

#fileDetail {
    color: #7E7E9A;
    font-size: 12px;
}
"""
