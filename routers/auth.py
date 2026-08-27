from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from database import get_db
from models import User
import models
from schemas import UserRegister
from utils import hash_password, verify_password
from oauth2 import create_access_token, get_current_user, require_role


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

@router.get("/me")
def get_my_profile(current_user=Depends(get_current_user)):
    return current_user



@router.post("/register")
def register(
    user_data: UserRegister,
    db: Session = Depends(get_db)
):
    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    new_user = User(
        full_name=user_data.full_name,
        email=user_data.email,
        password=hash_password(user_data.password),
        role=user_data.role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User registered successfully",
        "user_id": new_user.id
    }


@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = db.query(models.User).filter(
        models.User.email == form_data.username
    ).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    if not verify_password(form_data.password, str(user.password)):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    access_token = create_access_token({
        "user_id": user.id
    })

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
    
@router.get("/admin-test")
def admin_test(
    current_user=Depends(require_role("admin"))
):
    return {
        "message": "Admin authorization successful",
        "user": current_user.email
    }
    
@router.get("/doctor-test")
def doctor_test(
    current_user=Depends(require_role("doctor"))
):
    return {
        "message": "Doctor authorization successful",
        "user": current_user.email
    }