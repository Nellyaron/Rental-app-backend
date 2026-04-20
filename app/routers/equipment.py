from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from app.models import models
from app.schemas.schema import EquipmentCreate, EquipmentUpdate, EquipmentResponse
from typing import Optional, List

router = APIRouter(prefix="/equipment", tags=["Equipment"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def _build_equipment_payload(item: models.Equipment, db: Session) -> dict:
    company = db.query(models.User).filter(models.User.id == item.company_id).first()
    return {
        "id": item.id,
        "name": item.name,
        "type": item.type,
        "description": item.description,
        "image_url": item.image_url,
        "price_per_acre": item.price_per_acre,
        "is_available": item.is_available,
        "company_id": item.company_id,
        "company_name": company.name if company else None,
        "location": item.location,
    }


@router.get("", response_model=List[EquipmentResponse])
def list_equipment(
    type: Optional[str] = None,
    location: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    db: Session = Depends(get_db),
):
    query = db.query(models.Equipment)
    if type is not None:
        query = query.filter(models.Equipment.type == type)
    if location is not None:
        query = query.filter(models.Equipment.location == location)
    if min_price is not None:
        query = query.filter(models.Equipment.price_per_acre >= min_price)
    if max_price is not None:
        query = query.filter(models.Equipment.price_per_acre <= max_price)
    results = query.all()
    return [_build_equipment_payload(item, db) for item in results]


@router.get("/{equipment_id}", response_model=EquipmentResponse)
def get_equipment(equipment_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Equipment).filter(models.Equipment.id == equipment_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Equipment not found")
    return _build_equipment_payload(item, db)


@router.get("/my", response_model=List[EquipmentResponse])
def get_my_equipment(company_id: Optional[int] = None, db: Session = Depends(get_db)):
    query = db.query(models.Equipment)
    if company_id is not None:
        query = query.filter(models.Equipment.company_id == company_id)
    results = query.all()
    return [_build_equipment_payload(item, db) for item in results]


@router.post("", response_model=EquipmentResponse)
def add_equipment(equipment: EquipmentCreate, db: Session = Depends(get_db)):
    new_equipment = models.Equipment(
        name=equipment.name,
        type=equipment.type,
        description=equipment.description,
        image_url=equipment.image_url,
        price_per_acre=equipment.price_per_acre,
        location=equipment.location,
        is_available=equipment.is_available,
        company_id=equipment.company_id,
    )
    db.add(new_equipment)
    db.commit()
    db.refresh(new_equipment)
    return _build_equipment_payload(new_equipment, db)


@router.put("/{equipment_id}", response_model=EquipmentResponse)
def update_equipment(equipment_id: int, equipment: EquipmentUpdate, db: Session = Depends(get_db)):
    item = db.query(models.Equipment).filter(models.Equipment.id == equipment_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Equipment not found")

    item.name = equipment.name
    item.type = equipment.type
    item.description = equipment.description
    item.image_url = equipment.image_url
    item.price_per_acre = equipment.price_per_acre
    item.location = equipment.location
    item.is_available = equipment.is_available
    db.commit()
    db.refresh(item)
    return _build_equipment_payload(item, db)


@router.delete("/{equipment_id}")
def delete_equipment(equipment_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Equipment).filter(models.Equipment.id == equipment_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Equipment not found")
    db.delete(item)
    db.commit()
    return {"message": "Equipment deleted successfully"}
