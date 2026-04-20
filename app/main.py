from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from app.models import models
from app.routers import auth, equipment, payments, rentals

app = FastAPI(title="Smart Farming Equipment Rental System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

try:
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully")
except Exception as e:
    print(f"Database setup error: {e}")

try:
    app.include_router(auth.router)
    app.include_router(equipment.router)
    app.include_router(payments.router)
    app.include_router(rentals.router)
    print("All routers included successfully")
except Exception as e:
    print(f"Router inclusion error: {e}")


@app.get("/")
def home():
    return {"message": "Backend is running successfully"}
