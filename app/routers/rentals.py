from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from app.models import models
from app.schemas.schema import RentalCreate, RentalResponse, RentalStatusUpdate
from typing import Optional, List

router = APIRouter(prefix="/rentals", tags=["Rentals"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def _build_rental_payload(rental: models.Rental, db: Session) -> dict:
    equipment = db.query(models.Equipment).filter(models.Equipment.id == rental.equipment_id).first()
    company = None
    if equipment and equipment.company_id:
        company = db.query(models.User).filter(models.User.id == equipment.company_id).first()

    return {
        "id": rental.id,
        "farmer_id": rental.farmer_id,
        "equipment_id": rental.equipment_id,
        "equipment_name": equipment.name if equipment else None,
        "company_name": company.name if company else None,
        "start_date": rental.start_date,
        "end_date": rental.end_date,
        "area_in_acres": rental.area_in_acres,
        "total_cost": rental.total_cost,
        "status": rental.status,
        "payment_status": rental.payment_status,
    }


@router.post("", response_model=RentalResponse)
def create_rental(rental: RentalCreate, db: Session = Depends(get_db)):
    equipment = db.query(models.Equipment).filter(models.Equipment.id == rental.equipment_id).first()
    if not equipment:
        raise HTTPException(status_code=404, detail="Equipment not found")

    total_cost = equipment.price_per_acre * rental.area_in_acres
    new_rental = models.Rental(
        equipment_id=rental.equipment_id,
        farmer_id=rental.farmer_id,
        status="pending",
        start_date=rental.start_date,
        end_date=rental.end_date,
        area_in_acres=rental.area_in_acres,
        total_cost=total_cost,
        payment_status="pending",
    )
    db.add(new_rental)
    db.commit()
    db.refresh(new_rental)
    return _build_rental_payload(new_rental, db)


@router.get("/my", response_model=List[RentalResponse])
def get_my_rentals(farmer_id: Optional[int] = None, db: Session = Depends(get_db)):
    query = db.query(models.Rental)
    if farmer_id is not None:
        query = query.filter(models.Rental.farmer_id == farmer_id)
    rentals = query.all()
    return [_build_rental_payload(rental, db) for rental in rentals]


@router.get("/requests", response_model=List[RentalResponse])
def get_rental_requests(db: Session = Depends(get_db)):
    rentals = db.query(models.Rental).filter(models.Rental.status == "pending").all()
    return [_build_rental_payload(rental, db) for rental in rentals]


@router.put("/{rental_id}/status", response_model=RentalResponse)
def update_rental_status(rental_id: int, status_update: RentalStatusUpdate, db: Session = Depends(get_db)):
    rental = db.query(models.Rental).filter(models.Rental.id == rental_id).first()
    if not rental:
        raise HTTPException(status_code=404, detail="Rental not found")
    rental.status = status_update.status
    db.commit()
    db.refresh(rental)
    return _build_rental_payload(rental, db)


@router.get("/{rental_id}", response_model=RentalResponse)
def get_rental(rental_id: int, db: Session = Depends(get_db)):
    rental = db.query(models.Rental).filter(models.Rental.id == rental_id).first()
    if not rental:
        raise HTTPException(status_code=404, detail="Rental not found")
    return _build_rental_payload(rental, db)
