from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import random

from app.database import get_db
from app.models.user import User
from app.utils.email import send_otp_email
from app.auth.jwt_handler import create_access_token

from app.schemas.auth import (
    RegisterRequest,
    VerifyOTPRequest,
    LoginRequest,
    VerifyLoginRequest
)

router = APIRouter()


@router.post("/register")
def register_user(
    user: RegisterRequest,
    db: Session = Depends(get_db)
):
    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    otp = str(random.randint(100000, 999999))

    new_user = User(
        name=user.name,
        email=user.email,
        otp=otp,
        is_verified=False
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    send_otp_email(
        user.email,
        otp
    )

    return {
        "message": "OTP sent successfully to your email"
    }


@router.post("/verify-otp")
def verify_otp(
    request: VerifyOTPRequest,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.email == request.email
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if user.otp != request.otp:
        raise HTTPException(
            status_code=400,
            detail="Invalid OTP"
        )

    user.is_verified = True
    user.otp = None

    db.commit()

    return {
        "message": "User verified successfully"
    }


@router.post("/login")
def login_user(
    request: LoginRequest,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.email == request.email
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if not user.is_verified:
        raise HTTPException(
            status_code=400,
            detail="User not verified"
        )

    otp = str(random.randint(100000, 999999))

    user.otp = otp

    db.commit()

    send_otp_email(
        user.email,
        otp
    )

    return {
        "message": "Login OTP sent successfully"
    }


@router.post("/verify-login")
def verify_login(
    request: VerifyLoginRequest,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.email == request.email
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if user.otp != request.otp:
        raise HTTPException(
            status_code=400,
            detail="Invalid OTP"
        )

    user.otp = None

    db.commit()

    token = create_access_token(
        {"sub": user.email}
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }