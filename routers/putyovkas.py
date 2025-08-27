from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas import PutyovkaCreate, PutyovkaResponse
from models import Putyovka, Vehicle, Driver
from database import get_db
import qrcode
from datetime import datetime
import os

router = APIRouter(prefix="/putyovkas", tags=["Putyovkas"])

def generate_qr_code(putyovka_id: int) -> str:
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(f"putyovka_id:{putyovka_id}")
    qr.make(fit=True)
    qr_path = f"static/qr_codes/putyovka_{putyovka_id}.png"
    os.makedirs("static/qr_codes", exist_ok=True)
    qr.make_image(fill="black", back_color="white").save(qr_path)
    return qr_path

@router.post("/", response_model=PutyovkaResponse)
def create_putyovka(putyovka: PutyovkaCreate, db: Session = Depends(get_db)):
    vehicle = db.query(Vehicle).filter(Vehicle.id == putyovka.vehicle_id).first()
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    driver = db.query(Driver).filter(Driver.id == putyovka.driver_id).first()
    if not driver:
        raise HTTPException(status_code=404, detail="Driver not found")
    qr_code = generate_qr_code(0)  # Temporary ID
    new_putyovka = Putyovka(**putyovka.dict(), qr_code=qr_code)
    db.add(new_putyovka)
    db.commit()
    db.refresh(new_putyovka)
    # Update QR code with real ID
    new_putyovka.qr_code = generate_qr_code(new_putyovka.id)
    db.commit()
    return new_putyovka

@router.get("/", response_model=list[PutyovkaResponse])
def get_putyovkas(db: Session = Depends(get_db)):
    return db.query(Putyovka).all()

@router.get("/{id}", response_model=PutyovkaResponse)
def get_putyovka(id: int, db: Session = Depends(get_db)):
    putyovka = db.query(Putyovka).filter(Putyovka.id == id).first()
    if not putyovka:
        raise HTTPException(status_code=404, detail="Putyovka not found")
    return putyovka