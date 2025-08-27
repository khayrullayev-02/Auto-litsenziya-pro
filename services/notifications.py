from dotenv import load_dotenv
     import os
     import requests

     load_dotenv()

     TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
     SMS_API_KEY = os.getenv("SMS_API_KEY")

     class NotificationService:
         def send_telegram(self, chat_id: str, message: str):
             requests.post(
                 f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage",
                 json={"chat_id": chat_id, "text": message}
             )

         def send_sms(self, phone: str, message: str):
             requests.post(
                 "https://sms-api.uz/send",
                 headers={"Authorization": f"Bearer {SMS_API_KEY}"},
                 json={"phone": phone, "message": message}
             )