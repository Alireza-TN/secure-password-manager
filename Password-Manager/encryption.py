import base64
import os
from cryptography.fernet import Fernet


class EncryptionManager:
    """Handles encryption and decryption of passwords using Fernet symmetric encryption"""
    
    def __init__(self, key_file: str = "secret.key"):
        self.key_file = key_file
        self.key = self._load_or_generate_key()
        self.cipher_suite = Fernet(self.key)

    def _load_or_generate_key(self) -> bytes:
        """Load existing key or generate a new one if it doesn't exist"""
        if os.path.exists(self.key_file):
            with open(self.key_file, "rb") as key_file:
                return key_file.read()
        else:
            key = Fernet.generate_key()
            with open(self.key_file, "wb") as key_file:
                key_file.write(key)
            return key

    def encrypt(self, message: str) -> str:
        """Encrypt a string message"""
        encoded_message = message.encode()
        encrypted_message = self.cipher_suite.encrypt(encoded_message)
        return base64.urlsafe_b64encode(encrypted_message).decode()

    def decrypt(self, token: str) -> str:
        """Decrypt an encrypted string token"""
        decoded_token = base64.urlsafe_b64decode(token.encode())
        decrypted_message = self.cipher_suite.decrypt(decoded_token)
        return decrypted_message.decode()