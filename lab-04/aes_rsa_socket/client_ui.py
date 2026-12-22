import sys
import threading
from PyQt5.QtCore import pyqtSignal
from PyQt5.QtWidgets import (QApplication, QHBoxLayout, QLineEdit, QMessageBox,
                             QPushButton, QTextEdit, QVBoxLayout, QWidget)
from client import connect, encrypt_message, receive_messages

class ChatWindow(QWidget):
    message_received = pyqtSignal(str)
    disconnected = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setWindowTitle("AES RSA Chat")
        self.resize(480, 400)
        self.client_socket = None

        self.btn_connect = QPushButton("Connect")
        self.txt_chat = QTextEdit()
        self.txt_chat.setReadOnly(True)
        self.txt_message = QLineEdit()
        self.txt_message.setPlaceholderText("Enter message")
        self.btn_send = QPushButton("Send")

        row = QHBoxLayout()
        row.addWidget(self.txt_message)
        row.addWidget(self.btn_send)
        layout = QVBoxLayout(self)
        layout.addWidget(self.btn_connect)
        layout.addWidget(self.txt_chat)
        layout.addLayout(row)

        self.btn_connect.clicked.connect(self.connect_server)
        self.btn_send.clicked.connect(self.send_message)
        self.txt_message.returnPressed.connect(self.send_message)
        self.message_received.connect(lambda message: self.txt_chat.append("Received: " + message))
        self.disconnected.connect(self.on_disconnected)
        self.set_connected(False)

    def set_connected(self, connected):
        self.btn_connect.setEnabled(not connected)
        self.txt_message.setEnabled(connected)
        self.btn_send.setEnabled(connected)

    def connect_server(self):
        try:
            self.client_socket, self.aes_key = connect()
        except OSError as e:
            QMessageBox.warning(self, "Error", "Cannot connect to server: %s" % e)
            return
        self.set_connected(True)
        self.txt_chat.append("Connected to server")
        threading.Thread(target=self.receive, daemon=True).start()

    def receive(self):
        receive_messages(self.client_socket, self.aes_key, self.message_received.emit)
        self.disconnected.emit()

    def on_disconnected(self):
        self.set_connected(False)
        self.txt_chat.append("Disconnected")

    def send_message(self):
        message = self.txt_message.text()
        if not message:
            return
        try:
            self.client_socket.send(encrypt_message(self.aes_key, message))
        except OSError as e:
            QMessageBox.warning(self, "Error", "Cannot send message: %s" % e)
            return
        self.txt_chat.append("You: " + message)
        self.txt_message.clear()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ChatWindow()
    window.show()
    sys.exit(app.exec_())
