from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from database import SessionLocal
from app.models import models
from app.schemas.schema import PaymentCreate, PaymentResponse
from typing import Optional, List

router = APIRouter(prefix="/payments", tags=["Payments"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("", response_model=List[PaymentResponse])
def get_payments(rental_id: Optional[int] = None, db: Session = Depends(get_db)):
    query = db.query(models.Payment)
    if rental_id is not None:
        query = query.filter(models.Payment.rental_id == rental_id)
    return query.all()


@router.post("", response_model=PaymentResponse)
def create_payment(payment: PaymentCreate, db: Session = Depends(get_db)):
    rental = db.query(models.Rental).filter(models.Rental.id == payment.rental_id).first()
    if not rental:
        raise HTTPException(status_code=404, detail="Rental not found")

    paid_at = datetime.utcnow().isoformat()
    new_payment = models.Payment(
        rental_id=payment.rental_id,
        amount=payment.amount,
        status="completed",
        paid_at=paid_at,
    )
    db.add(new_payment)
    rental.payment_status = "paid"
    db.commit()
    db.refresh(new_payment)
    return new_payment
