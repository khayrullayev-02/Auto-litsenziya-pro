from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas import EmployeeCreate, EmployeeResponse
from models import Employee
from database import get_db
import bcrypt
import jwt
from datetime import datetime, timedelta
from fastapi.security import OAuth2PasswordBearer
from dotenv import load_dotenv
import os

load_dotenv()

SECRET_KEY = os.getenv("JWT_SECRET_KEY", "your_jwt_secret")
ALGORITHM = "HS256"
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register", response_model=EmployeeResponse)
def register(employee: EmployeeCreate, db: Session = Depends(get_db)):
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

@router.post("/login")
def login(login: str, password: str, db: Session = Depends(get_db)):
    employee = db.query(Employee).filter(Employee.login == login).first()
    if not employee or not bcrypt.checkpw(password.encode(), employee.password.encode()):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = jwt.encode({"sub": employee.id, "exp": datetime.utcnow() + timedelta(hours=24)}, SECRET_KEY, algorithm=ALGORITHM)
    return {"access_token": token, "token_type": "bearer"}