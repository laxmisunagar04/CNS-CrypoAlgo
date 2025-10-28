import numpy as np

def mod26_inv(matrix):
    """Find modular inverse of matrix mod 26."""
    det = int(np.round(np.linalg.det(matrix)))
    det_inv = pow(det % 26, -1, 26)
    matrix_mod_inv = (det_inv * np.round(det * np.linalg.inv(matrix)).astype(int)) % 26
    return matrix_mod_inv

def hill_encrypt(plaintext, key):
    plaintext = plaintext.replace(" ", "").upper()
    n = int(len(key) ** 0.5)
    if n * n != len(key):
        return "Invalid key length! Must form a square matrix."
    key_matrix = np.array([ord(c) - 65 for c in key.upper()]).reshape(n, n)

    while len(plaintext) % n != 0:
        plaintext += 'X'

    ciphertext = ""
    for i in range(0, len(plaintext), n):
        block = np.array([ord(c) - 65 for c in plaintext[i:i+n]])
        result = np.dot(key_matrix, block) % 26
        ciphertext += ''.join(chr(num + 65) for num in result)
    return ciphertext

def hill_decrypt(ciphertext, key):
    ciphertext = ciphertext.replace(" ", "").upper()
    n = int(len(key) ** 0.5)
    if n * n != len(key):
        return "Invalid key length! Must form a square matrix."
    key_matrix = np.array([ord(c) - 65 for c in key.upper()]).reshape(n, n)
    try:
        key_inv = mod26_inv(key_matrix)
    except Exception:
        return "Key matrix not invertible modulo 26!"

    plaintext = ""
    for i in range(0, len(ciphertext), n):
        block = np.array([ord(c) - 65 for c in ciphertext[i:i+n]])
        result = np.dot(key_inv, block) % 26
        plaintext += ''.join(chr(int(num) + 65) for num in result)
    return plaintext
