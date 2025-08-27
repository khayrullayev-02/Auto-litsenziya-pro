from dotenv import load_dotenv
import os
import requests
from uuid import uuid4
from fastapi import HTTPException

load_dotenv()

PAYME_API_KEY = os.getenv("PAYME_API_KEY")
CLICK_API_KEY = os.getenv("CLICK_API_KEY")

class PaymentService:
    def process_payment(self, amount: float, card_token: str, payment_type: str) -> dict:
        transaction_id = str(uuid4())
        try:
            response = requests.post(
                "https://api.payme.uz/v1/payments",
                headers={"Authorization": f"Bearer {PAYME_API_KEY}"},
                json={
                    "transaction_id": transaction_id,
                    "amount": amount,
                    "card_token": card_token,
                    "payment_type": payment_type
                }
            )
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            raise HTTPException(status_code=400, detail=f"Payment failed: {str(e)}")