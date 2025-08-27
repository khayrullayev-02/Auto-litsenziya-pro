from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas import LicenseCreate, LicenseResponse
from models import License, Vehicle
from database import get_db
from services.mygovuz import MyGovUzService

router = APIRouter(prefix="/licenses", tags=["Licenses"])

@router.post("/", response_model=LicenseResponse)
def create_license(license: LicenseCreate, db: Session = Depends(get_db)):
    vehicle = db.query(Vehicle).filter(Vehicle.id == license.vehicle_id).first()
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    mygovuz_service = MyGovUzService()
    mygovuz_response = mygovuz_service.request_license({"vehicle_id": license.vehicle_id, "data": license.dict()})
    if mygovuz_response.get("status") != "success":
        raise HTTPException(status_code=400, detail="My.gov.uz request failed")
    new_license = License(**license.dict(), status="pending")
    db.add(new_license)
    db.commit()
    db.refresh(new_license)
    return new_license

@router.get("/", response_model=list[LicenseResponse])
def get_licenses(db: Session = Depends(get_db)):
    return db.query(License).all()

@router.get("/{id}", response_model=LicenseResponse)
def get_license(id: int, db: Session = Depends(get_db)):
    license = db.query(License).filter(License.id == id).first()
    if not license:
        raise HTTPException(status_code=404, detail="License not found")
    return license

@router.put("/{id}", response_model=LicenseResponse)
def update_license(id: int, license: LicenseCreate, db: Session = Depends(get_db)):
    db_license = db.query(License).filter(License.id == id).first()
    if not db_license:
        raise HTTPException(status_code=404, detail="License not found")
    for key, value in license.dict().items():
        setattr(db_license, key, value)
    db.commit()
    db.refresh(db_license)
    return db_license

@router.delete("/{id}")
def delete_license(id: int, db: Session = Depends(get_db)):
    db_license = db.query(License).filter(License.id == id).first()
    if not db_license:
        raise HTTPException(status_code=404, detail="License not found")
    db.delete(db_license)
    db.commit()
    return {"message": "License deleted"}