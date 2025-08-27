from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

class CompanyCreate(BaseModel):
    inn: str
    name: str
    account_number: str

class CompanyResponse(CompanyCreate):
    id: int

class EmployeeCreate(BaseModel):
    full_name: str
    role: str
    login: str
    password: Optional[str] = None
    e_imzo_key: Optional[str] = None
    passport: str
    phone: str
    company_id: int

class EmployeeResponse(EmployeeCreate):
    id: int

class VehicleCreate(BaseModel):
    number: str
    model: str
    year: int
    insurance: str
    engine_type: str
    mileage: float
    load_capacity: Optional[float] = None
    axle_count: Optional[int] = None
    is_heavy: bool = False
    company_id: int

class VehicleResponse(VehicleCreate):
    id: int
    drivers: List["DriverResponse"] = []

class DriverCreate(BaseModel):
    full_name: str
    passport: str
    experience: int
    fines: Optional[str] = None
    phone: str
    email: Optional[str] = None

class DriverResponse(DriverCreate):
    id: int

class LicenseCreate(BaseModel):
    vehicle_id: int
    expiry_date: datetime
    mygovuz_ref: str

class LicenseResponse(LicenseCreate):
    id: int
    issue_date: datetime
    status: str

class PutyovkaCreate(BaseModel):
    vehicle_id: int
    driver_id: int
    qr_code: str

class PutyovkaResponse(PutyovkaCreate):
    id: int
    issue_date: datetime

class InspectionCreate(BaseModel):
    vehicle_id: int
    type: str
    status: str
    details: str

class InspectionResponse(InspectionCreate):
    id: int
    created_at: datetime

class PaymentCreate(BaseModel):
    vehicle_id: int
    amount: float
    payment_type: str
    token: str

class PaymentResponse(PaymentCreate):
    id: int
    payment_date: datetime
    status: str

class NotificationCreate(BaseModel):
    recipient_id: int
    message: str
    channel: str

class NotificationResponse(NotificationCreate):
    id: int
    sent_at: datetime