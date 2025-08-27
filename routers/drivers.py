from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas import DriverCreate, DriverResponse
from models import Driver
from database import get_db
from services.encryption import EncryptionService

router = APIRouter(prefix="/drivers", tags=["Drivers"])

@router.post("/", response_model=DriverResponse)
def create_driver(driver: DriverCreate, db: Session = Depends(get_db)):
    encryption_service = EncryptionService()
    db_driver = db.query(Driver).filter(Driver.passport == driver.passport).first()
    if db_driver:
        raise HTTPException(status_code=400, detail="Passport already exists")
    new_driver = Driver(**driver.dict())
    new_driver.passport = encryption_service.encrypt(driver.passport)  # PDPL uchun shifrlash
    db.add(new_driver)
    db.commit()
    db.refresh(new_driver)
    new_driver.passport = encryption_service.decrypt(new_driver.passport)  # Javobda ochiq shaklda
    return new_driver

@router.get("/", response_model=list[DriverResponse])
def get_drivers(db: Session = Depends(get_db)):
    drivers = db.query(Driver).all()
    encryption_service = EncryptionService()
    for driver in drivers:
        driver.passport = encryption_service.decrypt(driver.passport)
    return drivers

@router.get("/{id}", response_model=DriverResponse)
def get_driver(id: int, db: Session = Depends(get_db)):
    driver = db.query(Driver).filter(Driver.id == id).first()
    if not driver:
        raise HTTPException(status_code=404, detail="Driver not found")
    encryption_service = EncryptionService()
    driver.passport = encryption_service.decrypt(driver.passport)
    return driver

@router.put("/{id}", response_model=DriverResponse)
def update_driver(id: int, driver: DriverCreate, db: Session = Depends(get_db)):
    db_driver = db.query(Driver).filter(Driver.id == id).first()
    if not db_driver:
        raise HTTPException(status_code=404, detail="Driver not found")
    encryption_service = EncryptionService()
    for key, value in driver.dict().items():
        if key == "passport":
            value = encryption_service.encrypt(value)
        setattr(db_driver, key, value)
    db.commit()
    db.refresh(db_driver)
    db_driver.passport = encryption_service.decrypt(db_driver.passport)
    return db_driver

@router.patch("/{id}", response_model=DriverResponse)
def patch_driver(id: int, driver: DriverCreate, db: Session = Depends(get_db)):
    db_driver = db.query(Driver).filter(Driver.id == id).first()
    if not db_driver:
        raise HTTPException(status_code=404, detail="Driver not found")
    encryption_service = EncryptionService()
    for key, value in driver.dict(exclude_unset=True).items():
        if key == "passport":
            value = encryption_service.encrypt(value)
        setattr(db_driver, key, value)
    db.commit()
    db.refresh(db_driver)
    db_driver.passport = encryption_service.decrypt(db_driver.passport)
    return db_driver

@router.delete("/{id}")
def delete_driver(id: int, db: Session = Depends(get_db)):
    db_driver = db.query(Driver).filter(Driver.id == id).first()
    if not db_driver:
        raise HTTPException(status_code=404, detail="Driver not found")
    db.delete(db_driver)
    db.commit()
    return {"message": "Driver deleted"}