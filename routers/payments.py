from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas import PaymentCreate, PaymentResponse
from models import Payment, Vehicle
from database import get_db
from services.payment import PaymentService

router = APIRouter(prefix="/payments", tags=["Payments"])

@router.post("/", response_model=PaymentResponse)
def create_payment(payment: PaymentCreate, db: Session = Depends(get_db)):
    vehicle = db.query(Vehicle).filter(Vehicle.id == payment.vehicle_id).first()
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    payment_service = PaymentService()
    payment_result = payment_service.process_payment(payment.amount, payment.token, payment.payment_type)
    if payment_result.get("status") != "success":
        raise HTTPException(status_code=400, detail="Payment failed")
    new_payment = Payment(**payment.dict(), status="pending")
    db.add(new_payment)
    db.commit()
    db.refresh(new_payment)
    return new_payment

@router.post("/confirm/{id}")
def confirm_payment(id: int, db: Session = Depends(get_db)):
    payment = db.query(Payment).filter(Payment.id == id).first()
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    payment.status = "confirmed"
    db.commit()
    return {"message": "Payment confirmed"}

@router.get("/", response_model=list[PaymentResponse])
def get_payments(db: Session = Depends(get_db)):
    return db.query(Payment).all()