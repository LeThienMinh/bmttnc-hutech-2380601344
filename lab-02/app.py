from flask import Flask, render_template, request, json, abort
from cipher.caesar import CaesarCipher
from cipher.vigenere import VigenereCipher
from cipher.railfence import RailFenceCipher
from cipher.playfair import PlayFairCipher
from cipher.transposition import TranspositionCipher

app = Flask(__name__)

vigenere = VigenereCipher()
railfence = RailFenceCipher()
playfair = PlayFairCipher()
transposition = TranspositionCipher()

# Bài tập mở rộng 2.6: tên -> (tiêu đề, kiểu ô key, hàm mã hoá, hàm giải mã)
CIPHERS = {
    "vigenere": ("Vigenère Cipher", "text",
                 vigenere.vigenere_encrypt, vigenere.vigenere_decrypt),
    "railfence": ("Rail Fence Cipher", "number",
                  lambda t, k: railfence.rail_fence_encrypt(t, int(k)),
                  lambda t, k: railfence.rail_fence_decrypt(t, int(k))),
    "playfair": ("Playfair Cipher", "text",
                 lambda t, k: playfair.playfair_encrypt(t, playfair.create_playfair_matrix(k)),
                 lambda t, k: playfair.playfair_decrypt(t, playfair.create_playfair_matrix(k))),
    "transposition": ("Transposition Cipher", "number",
                      lambda t, k: transposition.encrypt(t, int(k)),
                      lambda t, k: transposition.decrypt(t, int(k))),
}

#router routes for home page
@app.route("/")
def home():
    return render_template('index.html')

#router routes for caesar cypher
@app.route("/caesar")
def caesar():
    return render_template('caesar.html')

@app.route("/encrypt", methods=['POST'])
def caesar_encrypt():
    text = request.form['inputPlainText']
    key = int(request.form['inputKeyPlain'])
    Caesar = CaesarCipher()
    encrypted_text = Caesar.encrypt_text(text, key)
    return f"text: {text}<br/>key: {key}<br/>encrypted text: {encrypted_text}"

@app.route("/decrypt", methods=['POST'])
def caesar_decrypt():
    text = request.form['inputCipherText']
    key = int(request.form['inputKeyCipher'])
    Caesar = CaesarCipher()
    decrypted_text = Caesar.decrypt_text(text, key)
    return f"text: {text}<br/>key: {key}<br/>decrypted text: {decrypted_text}"

#router routes for vigenere, railfence, playfair, transposition
@app.route("/<name>")
def cipher_page(name):
    if name not in CIPHERS:
        abort(404)
    title, key_type, _, _ = CIPHERS[name]
    return render_template('cipher.html', name=name, title=title, key_type=key_type)

@app.route("/<name>/encrypt", methods=['POST'])
def cipher_encrypt(name):
    if name not in CIPHERS:
        abort(404)
    text = request.form['inputPlainText']
    key = request.form['inputKeyPlain']
    encrypted_text = CIPHERS[name][2](text, key)
    return f"text: {text}<br/>key: {key}<br/>encrypted text: {encrypted_text}"

@app.route("/<name>/decrypt", methods=['POST'])
def cipher_decrypt(name):
    if name not in CIPHERS:
        abort(404)
    text = request.form['inputCipherText']
    key = request.form['inputKeyCipher']
    decrypted_text = CIPHERS[name][3](text, key)
    return f"text: {text}<br/>key: {key}<br/>decrypted text: {decrypted_text}"

#main function
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=True)
