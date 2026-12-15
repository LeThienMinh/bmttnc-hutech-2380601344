import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.classic import Ui_MainWindow
import requests

CIPHERS = {
    "Vigenère": "vigenere",
    "Rail Fence": "railfence",
    "Playfair": "playfair",
    "Transposition": "transposition",
}

class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)

    def url(self, action):
        name = CIPHERS[self.ui.cb_cipher.currentText()]
        return "http://127.0.0.1:5000/api/%s/%s" % (name, action)

    def show_message(self, text):
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Information)
        msg.setText(text)
        msg.exec_()

    def call_api_encrypt(self):
        payload = {
            "plain_text": self.ui.txt_plain_text.toPlainText(),
            "key": self.ui.txt_key.text()
        }
        try:
            response = requests.post(self.url("encrypt"), json=payload)
            if response.status_code == 200:
                data = response.json()
                self.ui.txt_cipher_text.setText(data["encrypted_text"])
                self.show_message("Encrypted Successfully")
            else:
                self.show_message("Error while calling API")
        except requests.exceptions.RequestException as e:
            self.show_message("Error: %s" % e)

    def call_api_decrypt(self):
        payload = {
            "cipher_text": self.ui.txt_cipher_text.toPlainText(),
            "key": self.ui.txt_key.text()
        }
        try:
            response = requests.post(self.url("decrypt"), json=payload)
            if response.status_code == 200:
                data = response.json()
                self.ui.txt_plain_text.setText(data["decrypted_text"])
                self.show_message("Decrypted Successfully")
            else:
                self.show_message("Error while calling API")
        except requests.exceptions.RequestException as e:
            self.show_message("Error: %s" % e)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
