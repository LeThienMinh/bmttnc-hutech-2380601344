import sys
import hashlib
from PyQt5.QtWidgets import (QApplication, QComboBox, QFormLayout, QPushButton,
                             QTextEdit, QWidget)
from md5_hash import md5

ALGORITHMS = {
    "MD5 (không dùng thư viện)": md5,
    "MD5": lambda data: hashlib.md5(data).hexdigest(),
    "SHA-256": lambda data: hashlib.sha256(data).hexdigest(),
    "SHA-3": lambda data: hashlib.sha3_256(data).hexdigest(),
    "BLAKE2": lambda data: hashlib.blake2b(data).hexdigest(),
}

class HashWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hash Functions")
        self.resize(560, 320)

        self.cb_algorithm = QComboBox()
        self.cb_algorithm.addItems(ALGORITHMS)
        self.txt_input = QTextEdit()
        self.txt_input.setAcceptRichText(False)
        self.btn_hash = QPushButton("Hash")
        self.txt_hash = QTextEdit()
        self.txt_hash.setReadOnly(True)

        layout = QFormLayout(self)
        layout.addRow("Algorithm:", self.cb_algorithm)
        layout.addRow("Plain Text:", self.txt_input)
        layout.addRow(self.btn_hash)
        layout.addRow("Hash Value:", self.txt_hash)

        self.btn_hash.clicked.connect(self.calculate_hash)

    def calculate_hash(self):
        algorithm = ALGORITHMS[self.cb_algorithm.currentText()]
        self.txt_hash.setPlainText(algorithm(self.txt_input.toPlainText().encode('utf-8')))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HashWindow()
    window.show()
    sys.exit(app.exec_())
