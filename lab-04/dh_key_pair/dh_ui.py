import sys
import threading
from cryptography.hazmat.primitives import serialization
from PyQt5.QtCore import pyqtSignal
from PyQt5.QtWidgets import (QApplication, QGridLayout, QLabel, QPushButton,
                             QTextEdit, QWidget)
from server import generate_dh_parameters, generate_server_key_pair
from client import generate_client_key_pair, derive_shared_secret

def to_pem(public_key):
    return public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    ).decode()

class DHWindow(QWidget):
    server_ready = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Diffie-Hellman Key Exchange")
        self.resize(900, 560)

        self.btn_server = QPushButton("1. Generate Server Key")
        self.btn_client = QPushButton("2. Generate Client Key")
        self.btn_exchange = QPushButton("3. Compute Shared Secret")
        self.btn_client.setEnabled(False)
        self.btn_exchange.setEnabled(False)
        self.lbl_status = QLabel()
        self.txt_server_key = QTextEdit()
        self.txt_client_key = QTextEdit()
        self.txt_server_secret = QTextEdit()
        self.txt_client_secret = QTextEdit()

        layout = QGridLayout(self)
        layout.addWidget(self.btn_server, 0, 0)
        layout.addWidget(self.btn_client, 0, 1)
        fields = [
            ("Server Public Key:", self.txt_server_key, 1, 0),
            ("Client Public Key:", self.txt_client_key, 1, 1),
            ("Server Shared Secret:", self.txt_server_secret, 4, 0),
            ("Client Shared Secret:", self.txt_client_secret, 4, 1),
        ]
        for text, field, row, column in fields:
            field.setReadOnly(True)
            layout.addWidget(QLabel(text), row, column)
            layout.addWidget(field, row + 1, column)
        layout.addWidget(self.btn_exchange, 3, 0, 1, 2)
        layout.addWidget(self.lbl_status, 6, 0, 1, 2)

        self.btn_server.clicked.connect(self.generate_server_key)
        self.btn_client.clicked.connect(self.generate_client_key)
        self.btn_exchange.clicked.connect(self.compute_shared_secret)
        self.server_ready.connect(self.on_server_ready)

    def generate_server_key(self):
        for button in (self.btn_server, self.btn_client, self.btn_exchange):
            button.setEnabled(False)
        for field in (self.txt_server_key, self.txt_client_key, self.txt_server_secret, self.txt_client_secret):
            field.clear()
        self.lbl_status.setText("Generating DH parameters, this can take a few minutes...")
        threading.Thread(target=self.run_server, daemon=True).start()

    def run_server(self):
        self.parameters = generate_dh_parameters()
        self.server_private, self.server_public = generate_server_key_pair(self.parameters)
        self.server_ready.emit()

    def on_server_ready(self):
        self.txt_server_key.setPlainText(to_pem(self.server_public))
        self.lbl_status.setText("Server key generated")
        self.btn_server.setEnabled(True)
        self.btn_client.setEnabled(True)

    def generate_client_key(self):
        self.client_private, self.client_public = generate_client_key_pair(self.parameters)
        self.txt_client_key.setPlainText(to_pem(self.client_public))
        self.txt_server_secret.clear()
        self.txt_client_secret.clear()
        self.lbl_status.setText("Client key generated")
        self.btn_exchange.setEnabled(True)

    def compute_shared_secret(self):
        server_secret = derive_shared_secret(self.server_private, self.client_public)
        client_secret = derive_shared_secret(self.client_private, self.server_public)
        self.txt_server_secret.setPlainText(server_secret.hex())
        self.txt_client_secret.setPlainText(client_secret.hex())
        self.lbl_status.setText("Shared secrets match" if server_secret == client_secret else "Shared secrets do not match")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DHWindow()
    window.show()
    sys.exit(app.exec_())
