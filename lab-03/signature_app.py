import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.signature import Ui_MainWindow
import requests

class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        for name in ["rsa", "ecc"]:
            getattr(self.ui, "btn_%s_gen_keys" % name).clicked.connect(lambda _, n=name: self.call_api_gen_keys(n))
            getattr(self.ui, "btn_%s_sign" % name).clicked.connect(lambda _, n=name: self.call_api_sign(n))
            getattr(self.ui, "btn_%s_verify" % name).clicked.connect(lambda _, n=name: self.call_api_verify(n))

    def show_message(self, text):
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Information)
        msg.setText(text)
        msg.exec_()

    def call_api_gen_keys(self, name):
        url = "http://127.0.0.1:5000/api/%s/generate_keys" % name
        try:
            response = requests.get(url)
            if response.status_code == 200:
                self.show_message("%s: %s" % (name.upper(), response.json()["message"]))
            else:
                self.show_message("Error while calling API")
        except requests.exceptions.RequestException as e:
            self.show_message("Error: %s" % e)

    def call_api_sign(self, name):
        url = "http://127.0.0.1:5000/api/%s/sign" % name
        payload = {
            "message": self.ui.txt_info.toPlainText(),
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                getattr(self.ui, "txt_%s_sign" % name).setText(response.json()["signature"])
                self.show_message("%s: Signed Successfully" % name.upper())
            else:
                self.show_message("Error while calling API")
        except requests.exceptions.RequestException as e:
            self.show_message("Error: %s" % e)

    def call_api_verify(self, name):
        url = "http://127.0.0.1:5000/api/%s/verify" % name
        payload = {
            "message": self.ui.txt_info.toPlainText(),
            "signature": getattr(self.ui, "txt_%s_sign" % name).toPlainText()
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                if response.json()["is_verified"]:
                    self.show_message("%s: Verified Successfully" % name.upper())
                else:
                    self.show_message("%s: Verified Fail" % name.upper())
            else:
                self.show_message("Error while calling API")
        except requests.exceptions.RequestException as e:
            self.show_message("Error: %s" % e)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
