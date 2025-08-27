from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas import NotificationCreate, NotificationResponse
from models import Notification, Employee
from database import get_db
from services.notifications import NotificationService

router = APIRouter(prefix="/notifications", tags=["Notifications"])

@router.post("/", response_model=NotificationResponse)
def create_notification(notification: NotificationCreate, db: Session = Depends(get_db)):
    employee = db.query(Employee).filter(Employee.id == notification.recipient_id).first()
    if not employee:
        raise HTTPException(status_code=404, detail="Recipient not found")
    notification_service = NotificationService()
    if notification.channel == "telegram":
        notification_service.send_telegram(employee.phone, notification.message)
    elif notification.channel == "sms":
        notification_service.send_sms(employee.phone, notification.message)
    new_notification = Notification(**notification.dict())
    db.add(new_notification)
    db.commit()
    db.refresh(new_notification)
    return new_notification

@router.get("/", response_model=list[NotificationResponse])
def get_notifications(db: Session = Depends(get_db)):
    return db.query(Notification).all()

@router.delete("/{id}")
def delete_notification(id: int, db: Session = Depends(get_db)):
    notification = db.query(Notification).filter(Notification.id == id).first()
    if not notification:
        raise HTTPException(status_code=404, detail="Notification not found")
    db.delete(notification)
    db.commit()
    return {"message": "Notification deleted"}