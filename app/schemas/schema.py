from datetime import datetime
from pydantic import BaseModel, EmailStr
from typing import Optional, List


class UserRegister(BaseModel):
    name: str
    email: EmailStr
    phone: str
    password: str
    location: str
    business_license_number: Optional[str] = None


class UserLogin(BaseModel):
    email: EmailStr
    password: str
    role: str


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str
    location: Optional[str] = None
    business_license_number: Optional[str] = None
    role: str
    token: Optional[str] = None

    class Config:
        orm_mode = True


class AuthResponse(BaseModel):
    user: UserResponse
    token: str


class EquipmentCreate(BaseModel):
    name: str
    type: str
    description: str
    price_per_acre: float
    image_url: str
    location: str
    company_id: Optional[int] = None
    is_available: bool = True


class EquipmentUpdate(BaseModel):
    name: str
    type: str
    description: str
    price_per_acre: float
    image_url: str
    location: str
    is_available: bool


class EquipmentResponse(BaseModel):
    id: int
    name: str
    type: str
    description: str
    image_url: str
    price_per_acre: float
    is_available: bool
    company_id: Optional[int] = None
    company_name: Optional[str] = None
    location: str

    class Config:
        orm_mode = True


class RentalCreate(BaseModel):
    equipment_id: int
    farmer_id: Optional[int] = None
    start_date: str
    end_date: str
    area_in_acres: float


class RentalStatusUpdate(BaseModel):
    status: str


class RentalResponse(BaseModel):
    id: int
    farmer_id: Optional[int] = None
    equipment_id: int
    equipment_name: Optional[str] = None
    company_name: Optional[str] = None
    start_date: str
    end_date: str
    area_in_acres: float
    total_cost: float
    status: str
    payment_status: str

    class Config:
        orm_mode = True


class PaymentCreate(BaseModel):
    rental_id: int
    amount: float


class PaymentResponse(BaseModel):
    id: int
    rental_id: int
    amount: float
    status: str
    paid_at: Optional[str] = None

    class Config:
        orm_mode = True
