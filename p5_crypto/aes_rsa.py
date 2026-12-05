# pip install cryptography
# python aes_rsa.py
#
# Encrypt and decrypt text with AES-256 (one shared key) and RSA-2048 (public key encrypts, private key decrypts).
import os
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

text = b"Hello Cloud Computing"

key, nonce = AESGCM.generate_key(256), os.urandom(12)     # AES: the same key does both jobs
secret = AESGCM(key).encrypt(nonce, text, None)
print("AES encrypted:", secret.hex())
print("AES decrypted:", AESGCM(key).decrypt(nonce, secret, None).decode())

private = rsa.generate_private_key(65537, 2048)           # RSA: two different keys
oaep = padding.OAEP(padding.MGF1(hashes.SHA256()), hashes.SHA256(), None)
secret = private.public_key().encrypt(text, oaep)
print("RSA encrypted:", secret.hex()[:60] + "...")
print("RSA decrypted:", private.decrypt(secret, oaep).decode())
