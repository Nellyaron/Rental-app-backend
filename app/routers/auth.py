from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from app.models import models
from app.schemas.schema import UserRegister, UserLogin, AuthResponse
import secrets

router = APIRouter(prefix="/auth", tags=["Auth"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def _create_token() -> str:
    return secrets.token_urlsafe(32)


def _build_user_payload(user: models.User, token: str) -> dict:
    return {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "phone": user.phone,
        "location": user.location,
        "business_license_number": user.business_license_number,
        "role": user.role,
        "token": token,
    }


def _create_user(user: UserRegister, role: str, db: Session) -> dict:
    existing_email = db.query(models.User).filter(models.User.email == user.email).first()
    existing_phone = db.query(models.User).filter(models.User.phone == user.phone).first()
    if existing_email or existing_phone:
        raise HTTPException(status_code=400, detail="User already exists")

    new_user = models.User(
        name=user.name,
        email=user.email,
        phone=user.phone,
        password=user.password,
        location=user.location,
        business_license_number=user.business_license_number,
        role=role,
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    token = _create_token()
    return {"user": _build_user_payload(new_user, token), "token": token}


@router.post("/login", response_model=AuthResponse)
def login_user(user: UserLogin, db: Session = Depends(get_db)):
    db_user = (
        db.query(models.User)
        .filter(
            models.User.email == user.email,
            models.User.password == user.password,
            models.User.role == user.role,
        )
        .first()
    )
    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = _create_token()
    return {"user": _build_user_payload(db_user, token), "token": token}


@router.post("/register/farmer", response_model=AuthResponse)
def register_farmer(user: UserRegister, db: Session = Depends(get_db)):
    return _create_user(user, "farmer", db)


@router.post("/register/company", response_model=AuthResponse)
def register_company(user: UserRegister, db: Session = Depends(get_db)):
    if not user.business_license_number:
        raise HTTPException(status_code=400, detail="business_license_number is required for company registration")
    return _create_user(user, "company", db)
