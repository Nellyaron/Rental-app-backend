from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey
from database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    phone = Column(String, unique=True, nullable=False)
    location = Column(String, nullable=True)
    business_license_number = Column(String, nullable=True)
    role = Column(String, nullable=False)  # farmer or company
    password = Column(String, nullable=False)


class Equipment(Base):
    __tablename__ = "equipment"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    type = Column(String, nullable=False)
    description = Column(String, nullable=True)
    image_url = Column(String, nullable=True)
    price_per_acre = Column(Float, nullable=False)
    is_available = Column(Boolean, default=True)
    company_id = Column(Integer, ForeignKey("users.id"))
    location = Column(String, nullable=True)


class Rental(Base):
    __tablename__ = "rentals"

    id = Column(Integer, primary_key=True, index=True)
    equipment_id = Column(Integer, ForeignKey("equipment.id"))
    farmer_id = Column(Integer, ForeignKey("users.id"))
    status = Column(String, default="pending")
    start_date = Column(String, nullable=True)
    end_date = Column(String, nullable=True)
    area_in_acres = Column(Float, nullable=True)
    total_cost = Column(Float, nullable=True)
    payment_status = Column(String, default="pending")


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    rental_id = Column(Integer, ForeignKey("rentals.id"))
    amount = Column(Float, nullable=False)
    status = Column(String, default="pending")
    paid_at = Column(String, nullable=True)
