from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import binascii

def rsa_demo(password):
    key = RSA.generate(2048)
    public_key = key.publickey()
    encryptor = PKCS1_OAEP.new(public_key)
    encrypted = encryptor.encrypt(password.encode())

    decryptor = PKCS1_OAEP.new(key)
    decrypted = decryptor.decrypt(encrypted).decode()

    return {
        "Password": password,
        "Encrypted": binascii.hexlify(encrypted).decode(),
        "Decrypted": decrypted
    }

if __name__ == "__main__":
    password = input("Enter password to encrypt: ")
    result = rsa_demo(password)
    for k, v in result.items():
        print(f"{k}: {v}")
