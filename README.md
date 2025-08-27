AvtoLitsenziya Pro
O‘zbekiston MCHJ va korxonalari uchun avtomobil litsenziyasi, putyovka va kunlik tekshiruv jarayonlarini avtomatlashtiruvchi backend tizimi.
Texnologiyalar

Framework: FastAPI (Python 3.10)
DB: PostgreSQL
Konteynerlash: Docker
Xavfsizlik: E-Imzo, bcrypt, JWT, AES-256
To‘lovlar: Payme/Click (tokenizatsiya)
Bildirishnomalar: Telegram/SMS

O'rnatish

Python 3.10 ni o'rnating: python --version
Docker Desktop ni o'rnating va WSL 2 ni faollashtiring.
Loyihani klonlang: git clone <repo_url>
Muhit o'zgaruvchilarni sozlang: .env faylini yarating.
pip install -r requirements.txt
Docker ni ishga tushiring: docker-compose up -d
API ni sinab ko'ring: http://localhost:8000/docs

Struktura

main.py: Asosiy FastAPI ilovasi
routers/: API endpointlari
services/: Integratsiyalar (E-Imzo, Payme, va boshqalar)
tests/: Pytest testlari

Qonunchilik

PDPL (O‘zbekiston shaxsiy ma'lumotlar qonuni)
Transport qoidalari (yuk avtomobillari uchun maxsus modullar)
