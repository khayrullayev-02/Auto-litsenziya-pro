from dotenv import load_dotenv
import os
from cryptography.fernet import Fernet


class EncryptionService:
    def __init__(self):
        load_dotenv()
        key = os.getenv("ENCRYPTION_KEY")
        if key is None:
            # Agar kalit yo‘q bo‘lsa, yangisini yaratamiz
            key = Fernet.generate_key().decode()
            os.environ["ENCRYPTION_KEY"] = key
        self.fernet = Fernet(key.encode())

    def encrypt(self, data: str) -> str:
        return self.fernet.encrypt(data.encode()).decode()

    def decrypt(self, token: str) -> str:
        return self.fernet.decrypt(token.encode()).decode()
