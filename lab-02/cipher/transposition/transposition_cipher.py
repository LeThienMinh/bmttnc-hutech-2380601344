class TranspositionCipher:
    def __init__(self):
        pass

    def encrypt(self, text, key):
        encrypted_text = ''
        for col in range(key):
            pointer = col
            while pointer < len(text):
                encrypted_text += text[pointer]
                pointer += key
        return encrypted_text

    def decrypt(self, text, key):
        # Bản mã được đọc lại thành ma trận key hàng x num_cols cột (có ô trống ở cột cuối)
        num_cols = -(-len(text) // key)
        num_empty = num_cols * key - len(text)
        decrypted_text = [''] * num_cols
        row, col = 0, 0
        for symbol in text:
            decrypted_text[col] += symbol
            col += 1
            if col == num_cols or (col == num_cols - 1 and row >= key - num_empty):
                col = 0
                row += 1
        return ''.join(decrypted_text)
