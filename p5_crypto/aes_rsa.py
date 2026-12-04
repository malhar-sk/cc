# pip install cryptography
# python aes_rsa.py
# python aes_rsa.py "my secret message"
#
# Encrypt and decrypt text with AES-256-GCM (symmetric key) and RSA-2048 OAEP (public/private key pair).
import os, sys
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

sys.stdout.reconfigure(errors="replace")          # never crash when the console cannot show a character
data = (sys.argv[1] if len(sys.argv) > 1 else "Hello Cloud Computing").encode()

# AES: the SAME secret key encrypts and decrypts
key, nonce = AESGCM.generate_key(bit_length=256), os.urandom(12)
cipher = AESGCM(key).encrypt(nonce, data, None)
print("AES cipher:", cipher.hex())
print("AES plain :", AESGCM(key).decrypt(nonce, cipher, None).decode())

# RSA: the PUBLIC key encrypts, only the PRIVATE key decrypts
if len(data) > 190:                               # RSA-2048 with OAEP-SHA256 holds at most 190 bytes
    print("RSA skipped: text longer than 190 bytes (real systems encrypt a short AES key with RSA)")
else:
    private = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    oaep = padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None)
    cipher = private.public_key().encrypt(data, oaep)
    print("RSA cipher:", cipher.hex()[:64] + "...")
    print("RSA plain :", private.decrypt(cipher, oaep).decode())
