# Vigenere Cipher Encryption and Decryption

def vigenere_encrypt(plaintext, key):
    plaintext = plaintext.upper()
    key = key.upper()
    cipher = ""
    key_index = 0

    for char in plaintext:
        if char.isalpha():
            shift = ord(key[key_index]) - ord('A')
            enc_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            cipher += enc_char
            key_index = (key_index + 1) % len(key)
        else:
            cipher += char

    return cipher


def vigenere_decrypt(ciphertext, key):
    ciphertext = ciphertext.upper()
    key = key.upper()
    plain = ""
    key_index = 0

    for char in ciphertext:
        if char.isalpha():
            shift = ord(key[key_index]) - ord('A')
            dec_char = chr((ord(char) - ord('A') - shift + 26) % 26 + ord('A'))
            plain += dec_char
            key_index = (key_index + 1) % len(key)
        else:
            plain += char

    return plain
