from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas import EmployeeCreate, EmployeeResponse
from models import Employee
from database import get_db
import bcrypt
from typing import List

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.post("/employees", response_model=EmployeeResponse)
def create_employee(employee: EmployeeCreate, db: Session = Depends(get_db)):
    if employee.password:
        hashed_password = bcrypt.hashpw(employee.password.encode(), bcrypt.gensalt())
        employee.password = hashed_password.decode()
    db_employee = db.query(Employee).filter(Employee.login == employee.login).first()
    if db_employee:
        raise HTTPException(status_code=400, detail="Login already exists")
    new_employee = Employee(**employee.dict())
    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)
    return new_employee

@router.get("/employees", response_model=List[EmployeeResponse])
def get_employees(role: str = None, status: str = None, db: Session = Depends(get_db)):
    query = db.query(Employee)
    if role:
        query = query.filter(Employee.role == role)
    if status:
        query = query.filter(Employee.status == status)
    return query.all()

@router.put("/employees/{id}", response_model=EmployeeResponse)
def update_employee(id: int, employee: EmployeeCreate, db: Session = Depends(get_db)):
    db_employee = db.query(Employee).filter(Employee.id == id).first()
    if not db_employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    for key, value in employee.dict().items():
        if key == "password" and value:
            value = bcrypt.hashpw(value.encode(), bcrypt.gensalt()).decode()
        setattr(db_employee, key, value)
    db.commit()
    db.refresh(db_employee)
    return db_employee

@router.patch("/employees/{id}", response_model=EmployeeResponse)
def patch_employee(id: int, employee: EmployeeCreate, db: Session = Depends(get_db)):
    db_employee = db.query(Employee).filter(Employee.id == id).first()
    if not db_employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    for key, value in employee.dict(exclude_unset=True).items():
        if key == "password" and value:
            value = bcrypt.hashpw(value.encode(), bcrypt.gensalt()).decode()
        setattr(db_employee, key, value)
    db.commit()
    db.refresh(db_employee)
    return db_employee

@router.delete("/employees/{id}")
def delete_employee(id: int, db: Session = Depends(get_db)):
    db_employee = db.query(Employee).filter(Employee.id == id).first()
    if not db_employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    db.delete(db_employee)
    db.commit()
    return {"message": "Employee deleted"}