from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas import InspectionCreate, InspectionResponse
from models import Inspection, Vehicle
from database import get_db

router = APIRouter(prefix="/inspections", tags=["Inspections"])

@router.post("/", response_model=InspectionResponse)
def create_inspection(inspection: InspectionCreate, db: Session = Depends(get_db)):
    vehicle = db.query(Vehicle).filter(Vehicle.id == inspection.vehicle_id).first()
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    new_inspection = Inspection(**inspection.dict())
    db.add(new_inspection)
    db.commit()
    db.refresh(new_inspection)
    return new_inspection

@router.get("/", response_model=list[InspectionResponse])
def get_inspections(status: str = None, db: Session = Depends(get_db)):
    query = db.query(Inspection)
    if status:
        query = query.filter(Inspection.status == status)
    return query.all()

@router.get("/{id}", response_model=InspectionResponse)
def get_inspection(id: int, db: Session = Depends(get_db)):
    inspection = db.query(Inspection).filter(Inspection.id == id).first()
    if not inspection:
        raise HTTPException(status_code=404, detail="Inspection not found")
    return inspection

@router.put("/{id}", response_model=InspectionResponse)
def update_inspection(id: int, inspection: InspectionCreate, db: Session = Depends(get_db)):
    db_inspection = db.query(Inspection).filter(Inspection.id == id).first()
    if not db_inspection:
        raise HTTPException(status_code=404, detail="Inspection not found")
    for key, value in inspection.dict().items():
        setattr(db_inspection, key, value)
    db.commit()
    db.refresh(db_inspection)
    return db_inspection