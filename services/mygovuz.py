from dotenv import load_dotenv
import os
import requests
from fastapi import HTTPException

load_dotenv()

MYGOVUZ_API_KEY = os.getenv("MYGOVUZ_API_KEY")

class MyGovUzService:
    def request_license(self, vehicle_data: dict) -> dict:
        try:
            response = requests.post(
                "https://my.gov.uz/api/license/request",
                headers={"Authorization": f"Bearer {MYGOVUZ_API_KEY}"},
                json=vehicle_data
            )
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            raise HTTPException(status_code=503, detail=f"My.gov.uz API error: {str(e)}")