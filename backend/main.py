from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel
from datetime import datetime
from typing import List
import os
from dotenv import load_dotenv

load_dotenv()

# Database setup - PostgreSQL from Render
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost/pgmt")
# Handle psycopg2 URL format compatibility
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Models
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    phone = Column(String, unique=True, index=True)
    aadhar = Column(String, unique=True, index=True)
    is_admin = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class Meal(Base):
    __tablename__ = "meals"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True)
    meal_type = Column(String)  # breakfast, lunch, dinner
    date = Column(String)
    is_eating = Column(Boolean)
    veg_non_veg = Column(String)  # veg, non_veg, none
    created_at = Column(DateTime, default=datetime.utcnow)

class ServiceRequest(Base):
    __tablename__ = "service_requests"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True)
    issue = Column(String)
    status = Column(String, default="Pending")  # Pending, Fixed
    created_at = Column(DateTime, default=datetime.utcnow)
    resolved_at = Column(DateTime, nullable=True)

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class UserCreate(BaseModel):
    phone: str
    name: str = 'User'
    aadhar: str = ''

class UserResponse(BaseModel):
    id: int
    name: str
    phone: str
    aadhar: str
    is_admin: bool
    created_at: datetime

class MealCreate(BaseModel):
    user_id: int
    meal_type: str
    date: str
    is_eating: bool
    veg_non_veg: str

class MealResponse(BaseModel):
    id: int
    user_id: int
    meal_type: str
    date: str
    is_eating: bool
    veg_non_veg: str

class ServiceRequestCreate(BaseModel):
    user_id: int
    issue: str

class ServiceRequestUpdate(BaseModel):
    status: str

class ServiceRequestResponse(BaseModel):
    id: int
    user_id: int
    issue: str
    status: str
    created_at: datetime
    resolved_at: datetime = None

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Auth routes
@app.post("/api/auth/login", response_model=UserResponse)
def login(user_data: UserCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.phone == user_data.phone).first()
    if not user:
        # Check if this is the admin phone number
        is_admin = (user_data.phone == '9999999999')
        user = User(name=user_data.name, phone=user_data.phone, aadhar=user_data.aadhar, is_admin=is_admin)
        db.add(user)
        db.commit()
        db.refresh(user)
    return user

# User routes
@app.get("/api/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# Meal routes
@app.post("/api/meals", response_model=MealResponse)
def create_meal(meal: MealCreate, db: Session = Depends(get_db)):
    # Check if meal already exists for this user/date/meal_type
    existing_meal = db.query(Meal).filter(
        Meal.user_id == meal.user_id,
        Meal.date == meal.date,
        Meal.meal_type == meal.meal_type
    ).first()
    
    if existing_meal:
        # Update existing meal
        existing_meal.is_eating = meal.is_eating
        existing_meal.veg_non_veg = meal.veg_non_veg
        db.commit()
        db.refresh(existing_meal)
        return existing_meal
    else:
        # Create new meal
        new_meal = Meal(
            user_id=meal.user_id,
            meal_type=meal.meal_type,
            date=meal.date,
            is_eating=meal.is_eating,
            veg_non_veg=meal.veg_non_veg
        )
        db.add(new_meal)
        db.commit()
        db.refresh(new_meal)
        return new_meal

@app.get("/api/meals/{date}", response_model=List[MealResponse])
def get_meals_by_date(date: str, db: Session = Depends(get_db)):
    meals = db.query(Meal).filter(Meal.date == date).all()
    return meals

@app.put("/api/meals/{meal_id}")
def update_meal(meal_id: int, meal: MealCreate, db: Session = Depends(get_db)):
    existing_meal = db.query(Meal).filter(Meal.id == meal_id).first()
    if not existing_meal:
        raise HTTPException(status_code=404, detail="Meal not found")
    existing_meal.is_eating = meal.is_eating
    existing_meal.veg_non_veg = meal.veg_non_veg
    db.commit()
    db.refresh(existing_meal)
    return existing_meal

# Service Request routes
@app.post("/api/service-requests", response_model=ServiceRequestResponse)
def create_service_request(request: ServiceRequestCreate, db: Session = Depends(get_db)):
    new_request = ServiceRequest(user_id=request.user_id, issue=request.issue)
    db.add(new_request)
    db.commit()
    db.refresh(new_request)
    return new_request

@app.get("/api/service-requests", response_model=List[ServiceRequestResponse])
def get_all_service_requests(db: Session = Depends(get_db)):
    requests = db.query(ServiceRequest).all()
    return requests

@app.get("/api/service-requests/user/{user_id}", response_model=List[ServiceRequestResponse])
def get_user_service_requests(user_id: int, db: Session = Depends(get_db)):
    requests = db.query(ServiceRequest).filter(ServiceRequest.user_id == user_id).all()
    return requests

@app.put("/api/service-requests/{request_id}", response_model=ServiceRequestResponse)
def update_service_request(request_id: int, update: ServiceRequestUpdate, db: Session = Depends(get_db)):
    request = db.query(ServiceRequest).filter(ServiceRequest.id == request_id).first()
    if not request:
        raise HTTPException(status_code=404, detail="Request not found")
    request.status = update.status
    if update.status == "Fixed":
        request.resolved_at = datetime.utcnow()
    db.commit()
    db.refresh(request)
    return request

# Admin dashboard
@app.get("/api/admin/meal-summary/{date}")
def get_meal_summary(date: str, db: Session = Depends(get_db)):
    meals = db.query(Meal).filter(Meal.date == date).all()
    veg_count = len([m for m in meals if m.is_eating and m.veg_non_veg == "veg"])
    non_veg_count = len([m for m in meals if m.is_eating and m.veg_non_veg == "non_veg"])
    total_eating = len([m for m in meals if m.is_eating])
    return {"total_eating": total_eating, "veg": veg_count, "non_veg": non_veg_count}

@app.get("/api/health")
def health_check():
    return {"status": "ok"}
