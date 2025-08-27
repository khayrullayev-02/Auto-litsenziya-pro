from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from models import License, Inspection, Payment
from database import get_db
from fastapi.responses import FileResponse
import pandas as pd
import os

router = APIRouter(prefix="/stats", tags=["Stats"])

@router.get("/")
def get_stats(db: Session = Depends(get_db)):
    license_count = db.query(License).count()
    inspection_count = db.query(Inspection).count()
    payment_total = db.query(Payment).filter(Payment.status == "confirmed").count()
    return {
        "licenses": license_count,
        "inspections": inspection_count,
        "payments": payment_total
    }

@router.get("/export")
def export_stats(db: Session = Depends(get_db)):
    licenses = db.query(License).all()
    data = [{"id": l.id, "vehicle_id": l.vehicle_id, "status": l.status} for l in licenses]
    df = pd.DataFrame(data)
    export_path = "static/exports/stats.csv"
    os.makedirs("static/exports", exist_ok=True)
    df.to_csv(export_path, index=False)
    return FileResponse(export_path, filename="stats.csv")