from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime

class Company(Base):
    __tablename__ = "companies"
    id = Column(Integer, primary_key=True, index=True)
    inn = Column(String, unique=True, index=True)
    name = Column(String)
    account_number = Column(String)
    employees = relationship("Employee", back_populates="company")
    vehicles = relationship("Vehicle", back_populates="company")

class Employee(Base):
    __tablename__ = "employees"
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String)
    role = Column(String)  # Direktor, Haydovchi, Texnik, Tibbiy, Hisobchi, Super Admin
    login = Column(String, unique=True)
    password = Column(String, nullable=True)
    e_imzo_key = Column(String, nullable=True)
    passport = Column(String, unique=True)
    phone = Column(String)
    company_id = Column(Integer, ForeignKey("companies.id"))
    company = relationship("Company", back_populates="employees")

class Vehicle(Base):
    __tablename__ = "vehicles"
    id = Column(Integer, primary_key=True, index=True)
    number = Column(String, unique=True)
    model = Column(String)
    year = Column(Integer)
    insurance = Column(String)
    engine_type = Column(String)
    mileage = Column(Float)
    load_capacity = Column(Float, nullable=True)  # Yuk avtomobillari uchun
    axle_count = Column(Integer, nullable=True)  # Yuk avtomobillari uchun
    is_heavy = Column(Boolean, default=False)   # Oddiy/yuk avtomobili
    company_id = Column(Integer, ForeignKey("companies.id"))
    company = relationship("Company", back_populates="vehicles")
    drivers = relationship("Driver", secondary="vehicle_drivers")

class Driver(Base):
    __tablename__ = "drivers"
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String)
    passport = Column(String, unique=True)
    experience = Column(Integer)  # Tajriba (yillarda)
    fines = Column(String, nullable=True)  # Jarimalar
    phone = Column(String)
    email = Column(String, nullable=True)

class VehicleDriver(Base):
    __tablename__ = "vehicle_drivers"
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), primary_key=True)
    driver_id = Column(Integer, ForeignKey("drivers.id"), primary_key=True)

class License(Base):
    __tablename__ = "licenses"
    id = Column(Integer, primary_key=True, index=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"))
    issue_date = Column(DateTime, default=datetime.utcnow)
    expiry_date = Column(DateTime)
    status = Column(String)  # active, expired, pending
    mygovuz_ref = Column(String)  # My.gov.uz dan kelgan ID

class Putyovka(Base):
    __tablename__ = "putyovkas"
    id = Column(Integer, primary_key=True, index=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"))
    driver_id = Column(Integer, ForeignKey("drivers.id"))
    issue_date = Column(DateTime, default=datetime.utcnow)
    qr_code = Column(String)  # QR kod manzili yoki ma'lumot

class Inspection(Base):
    __tablename__ = "inspections"
    id = Column(Integer, primary_key=True, index=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"))
    type = Column(String)  # technical, medical
    status = Column(String)  # pass, fail
    details = Column(String)  # Tormozlar, qon bosimi, va h.k.
    created_at = Column(DateTime, default=datetime.utcnow)

class Payment(Base):
    __tablename__ = "payments"
    id = Column(Integer, primary_key=True, index=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"))
    amount = Column(Float)
    payment_type = Column(String)  # putyovka, license, fine
    payment_date = Column(DateTime, default=datetime.utcnow)
    token = Column(String)  # Payme/Click tokeni
    status = Column(String)  # pending, confirmed, failed

class Notification(Base):
    __tablename__ = "notifications"
    id = Column(Integer, primary_key=True, index=True)
    recipient_id = Column(Integer, ForeignKey("employees.id"))
    message = Column(String)
    channel = Column(String)  # telegram, sms
    sent_at = Column(DateTime, default=datetime.utcnow)