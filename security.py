import bcrypt
import hashlib
import base64
from cryptography.fernet import Fernet
# 密碼 hash

def hash_password(password):

    return bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    )
def verify_password(password, hashed):

    return bcrypt.checkpw(
        password.encode(),
        hashed
    )

# 使用者
def generate_key(password):

    digest = hashlib.sha256(
        password.encode()
    ).digest()

    return base64.urlsafe_b64encode(digest)
# 加密
def encrypt_data(text, key):

    cipher = Fernet(key)

    return cipher.encrypt(
        str(text).encode()
    ).decode()
# 解密
def decrypt_data(text, key):

    cipher = Fernet(key)

    return cipher.decrypt(
        text.encode()
    ).decode()