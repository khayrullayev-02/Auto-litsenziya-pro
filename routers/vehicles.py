from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas import VehicleCreate, VehicleResponse
from models import Vehicle, VehicleDriver
from database import get_db

router = APIRouter(prefix="/vehicles", tags=["Vehicles"])

@router.post("/", response_model=VehicleResponse)
def create_vehicle(vehicle: VehicleCreate, db: Session = Depends(get_db)):
    db_vehicle = db.query(Vehicle).filter(Vehicle.number == vehicle.number).first()
    if db_vehicle:
        raise HTTPException(status_code=400, detail="Vehicle number already exists")
    new_vehicle = Vehicle(**vehicle.dict())
    db.add(new_vehicle)
    db.commit()
    db.refresh(new_vehicle)
    return new_vehicle

@router.get("/", response_model=list[VehicleResponse])
def get_vehicles(is_heavy: bool = None, db: Session = Depends(get_db)):
    query = db.query(Vehicle)
    if is_heavy is not None:
        query = query.filter(Vehicle.is_heavy == is_heavy)
    return query.all()

@router.get("/{id}", response_model=VehicleResponse)
def get_vehicle(id: int, db: Session = Depends(get_db)):
    vehicle = db.query(Vehicle).filter(Vehicle.id == id).first()
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return vehicle

@router.put("/{id}", response_model=VehicleResponse)
def update_vehicle(id: int, vehicle: VehicleCreate, db: Session = Depends(get_db)):
    db_vehicle = db.query(Vehicle).filter(Vehicle.id == id).first()
    if not db_vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    for key, value in vehicle.dict().items():
        setattr(db_vehicle, key, value)
    db.commit()
    db.refresh(db_vehicle)
    return db_vehicle

@router.patch("/{id}", response_model=VehicleResponse)
def patch_vehicle(id: int, vehicle: VehicleCreate, db: Session = Depends(get_db)):
    db_vehicle = db.query(Vehicle).filter(Vehicle.id == id).first()
    if not db_vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    for key, value in vehicle.dict(exclude_unset=True).items():
        setattr(db_vehicle, key, value)
    db.commit()
    db.refresh(db_vehicle)
    return db_vehicle

@router.delete("/{id}")
def delete_vehicle(id: int, db: Session = Depends(get_db)):
    db_vehicle = db.query(Vehicle).filter(Vehicle.id == id).first()
    if not db_vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    db.delete(db_vehicle)
    db.commit()
    return {"message": "Vehicle deleted"}

@router.post("/{vehicle_id}/drivers")
def assign_driver(vehicle_id: int, driver_id: int, db: Session = Depends(get_db)):
    vehicle = db.query(Vehicle).filter(Vehicle.id == vehicle_id).first()
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    driver = db.query(Driver).filter(Driver.id == driver_id).first()
    if not driver:
        raise HTTPException(status_code=404, detail="Driver not found")
    # Trigger avtomatik 2 haydovchi cheklovini tekshiradi
    new_assignment = VehicleDriver(vehicle_id=vehicle_id, driver_id=driver_id)
    db.add(new_assignment)
    db.commit()
    return {"message": "Driver assigned"}