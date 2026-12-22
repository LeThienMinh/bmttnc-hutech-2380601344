from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad
import tornado.ioloop
import tornado.web
import tornado.websocket

aes_key = get_random_bytes(16)

def encrypt_message(key, message):
    cipher = AES.new(key, AES.MODE_CBC)
    ciphertext = cipher.encrypt(pad(message.encode(), AES.block_size))
    return cipher.iv + ciphertext

class AESWebSocketServer(tornado.websocket.WebSocketHandler):
    def on_message(self, message):
        encrypted = encrypt_message(aes_key, message).hex()
        print(f"Received: {message} -> Encrypted: {encrypted}")
        self.write_message(encrypted)

def main():
    app = tornado.web.Application([(r"/websocket/", AESWebSocketServer)])
    app.listen(8889)
    tornado.ioloop.IOLoop.current().start()

if __name__ == "__main__":
    main()
