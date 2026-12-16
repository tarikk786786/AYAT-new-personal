"""PyQt6 Native Desktop HUD Window for AYAT (Mark-LVIII Foundation)."""

import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QTextEdit, QLineEdit, QPushButton, QFrame
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QPalette, QColor

class AYATMainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AYAT — Personal Intelligence (Mark-LVIII Foundation)")
        self.resize(1100, 750)
        self.init_ui()

    def init_ui(self):
        # Apply Deep Emerald & Champagne Gold dark theme
        palette = QPalette()
        palette.setColor(QPalette.ColorRole.Window, QColor(6, 18, 14))
        palette.setColor(QPalette.ColorRole.WindowText, QColor(224, 242, 236))
        palette.setColor(QPalette.ColorRole.Base, QColor(13, 35, 27))
        palette.setColor(QPalette.ColorRole.Text, QColor(224, 242, 236))
        palette.setColor(QPalette.ColorRole.Button, QColor(13, 35, 27))
        palette.setColor(QPalette.ColorRole.ButtonText, QColor(212, 175, 55))
        self.setPalette(palette)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(15)

        # Header
        header_layout = QHBoxLayout()
        title_label = QLabel("AYAT PERSONAL INTELLIGENCE")
        title_font = QFont("Segoe UI", 16, QFont.Weight.Bold)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: #d4af37; letter-spacing: 2px;")

        self.status_label = QLabel("STATUS: ACTIVE &bull; LISTENING")
        self.status_label.setStyleSheet("color: #4ade80; font-weight: bold; font-size: 12px;")

        header_layout.addWidget(title_label)
        header_layout.addStretch()
        header_layout.addWidget(self.status_label)
        main_layout.addLayout(header_layout)

        # Divider line
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setStyleSheet("background-color: #d4af37; max-height: 2px; border: none;")
        main_layout.addWidget(line)

        # Chat / Conversation Display
        self.chat_display = QTextEdit()
        self.chat_display.setReadOnly(True)
        self.chat_display.setStyleSheet("""
            background-color: #0d231b;
            color: #e0f2ec;
            border: 1px solid rgba(212, 175, 55, 0.3);
            border-radius: 10px;
            padding: 15px;
            font-size: 14px;
        """)
        self.chat_display.append("<b>AYAT:</b> Namaste Tarik! I am your personal intelligence companion. How can I assist you today?")
        main_layout.addWidget(self.chat_display)

        # Input Layout
        input_layout = QHBoxLayout()
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Ask AYAT anything or request a task...")
        self.input_field.setStyleSheet("""
            background-color: #0d231b;
            color: #e0f2ec;
            border: 1px solid rgba(212, 175, 55, 0.3);
            border-radius: 8px;
            padding: 12px;
            font-size: 14px;
        """)
        self.input_field.returnPressed.connect(self.send_message)

        send_btn = QPushButton("Send")
        send_btn.setStyleSheet("""
            background-color: #d4af37;
            color: #06120e;
            font-weight: bold;
            border-radius: 8px;
            padding: 12px 24px;
            font-size: 14px;
        """)
        send_btn.clicked.connect(self.send_message)

        input_layout.addWidget(self.input_field)
        input_layout.addWidget(send_btn)
        main_layout.addLayout(input_layout)

        # Footer info
        footer_label = QLabel("Mark-LVIII Foundation • Made by Tarik • 4GB RAM Target • INR 0 Cost Policy")
        footer_label.setStyleSheet("color: #8fa89b; font-size: 11px;")
        footer_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(footer_label)

    def send_message(self):
        text = self.input_field.text().strip()
        if not text:
            return
        self.chat_display.append(f"<b>You:</b> {text}")
        self.input_field.clear()

        # Simulated intelligent companion response
        reply = f"Namaste! I processed your request: '{text}'. All systems running locally."
        self.chat_display.append(f"<b>AYAT:</b> {reply}")

def run_desktop_app():
    app = QApplication(sys.argv)
    window = AYATMainWindow()
    window.show()
    sys.exit(app.exec())
