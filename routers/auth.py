import secrets
import hashlib
from datetime import datetime
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session
from typing import Optional

from database import get_db
from models.user import User

router = APIRouter(prefix="/api/auth", tags=["auth"])

# ── helpers ──────────────────────────────────────────────────────────────────

def hash_password(pwd: str) -> str:
    return hashlib.sha256(pwd.encode()).hexdigest()

def verify_password(plain: str, hashed: str) -> bool:
    return hash_password(plain) == hashed

def generate_password() -> str:
    """Generate a memorable temp password like Karta@3F7x"""
    suffix = secrets.token_hex(3).upper()
    return f"Karta@{suffix}"

def generate_employee_id(db: Session) -> str:
    count = db.query(User).count()
    return f"EMP_{1000 + count + 1}"

# ── schemas ───────────────────────────────────────────────────────────────────

class RegisterRequest(BaseModel):
    full_name: str
    email: str
    department: Optional[str] = ""
    requested_role: str = "analyst"  # 'analyst' or 'admin'

class LoginRequest(BaseModel):
    email: str
    password: str

class ApproveRequest(BaseModel):
    user_id: int

class RejectRequest(BaseModel):
    user_id: int

# ── endpoints ─────────────────────────────────────────────────────────────────

@router.post("/register")
def register(req: RegisterRequest, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == req.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered.")

    user = User(
        full_name=req.full_name,
        email=req.email,
        department=req.department,
        role=req.requested_role,
        status="pending"
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"message": "Registration submitted. Await admin approval.", "id": user.id}


@router.post("/login")
def login(req: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == req.email).first()

    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials.")
    if user.status != "approved":
        raise HTTPException(status_code=403, detail="Account pending approval. Contact your administrator.")
    if not user.hashed_password or not verify_password(req.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials.")

    return {
        "message": "Login successful",
        "role": user.role,
        "email": user.email,
        "full_name": user.full_name,
        "employee_id": user.employee_id
    }


@router.get("/users/pending")
def get_pending_users(db: Session = Depends(get_db)):
    return [
        {
            "id": u.id,
            "full_name": u.full_name,
            "email": u.email,
            "department": u.department,
            "role": u.role,
            "status": u.status,
            "created_at": u.created_at.isoformat() if u.created_at else None
        }
        for u in db.query(User).filter(User.status == "pending").all()
    ]


@router.get("/users/all")
def get_all_users(db: Session = Depends(get_db)):
    return [
        {
            "id": u.id,
            "full_name": u.full_name,
            "email": u.email,
            "employee_id": u.employee_id,
            "department": u.department,
            "role": u.role,
            "status": u.status,
            "created_at": u.created_at.isoformat() if u.created_at else None,
            "approved_at": u.approved_at.isoformat() if u.approved_at else None
        }
        for u in db.query(User).order_by(User.created_at.desc()).all()
    ]


@router.post("/approve")
def approve_user(req: ApproveRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == req.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found.")

    # Generate credentials
    temp_password = generate_password()
    emp_id = generate_employee_id(db)

    user.hashed_password = hash_password(temp_password)
    user.employee_id = emp_id
    user.status = "approved"
    user.approved_at = datetime.utcnow()
    db.commit()

    return {
        "message": f"User approved successfully.",
        "employee_id": emp_id,
        "email": user.email,
        "password": temp_password,   # shown once to admin, then hashed
        "role": user.role
    }


@router.post("/reject")
def reject_user(req: RejectRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == req.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found.")
    user.status = "rejected"
    db.commit()
    return {"message": "User rejected."}
