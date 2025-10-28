from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import base64

# Generate a temporary key pair (for demo)
key_pair = RSA.generate(1024)
public_key = key_pair.publickey()

def rsa_encrypt(text):
    cipher = PKCS1_OAEP.new(public_key)
    encrypted = cipher.encrypt(text.encode())
    return base64.b64encode(encrypted).decode()

def rsa_decrypt(ciphertext):
    cipher = PKCS1_OAEP.new(key_pair)
    decrypted = cipher.decrypt(base64.b64decode(ciphertext))
    return decrypted.decode()
