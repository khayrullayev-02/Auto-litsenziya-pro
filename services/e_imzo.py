from dotenv import load_dotenv
import os
import requests

load_dotenv()

E_IMZO_API_KEY = os.getenv("E_IMZO_API_KEY")

class EImzoService:
    def verify_e_imzo(self, e_imzo_key: str) -> bool:
        # E-Imzo API bilan so'rov (haqiqiy API ga moslashtiring)
        response = requests.post(
            "https://e-imzo.uz/api/verify",
            headers={"Authorization": f"Bearer {E_IMZO_API_KEY}"},
            json={"key": e_imzo_key}
        )
        return response.status_code == 200