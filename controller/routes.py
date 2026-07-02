from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from database import get_db
from dto.userDto import LoginRequest

from services.auth_service import login, signup

router = APIRouter()

@router.post("/login")
def login_api(
    request: LoginRequest,
    db: Session = Depends(get_db)
):

    token = login(
        db,
        request.username,
        request.password
    )

    if token is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    return {
        "access_token": token,
        "token_type": "Bearer"
    }

@router.post("/signup")
def signup_api(
    request: LoginRequest,
    db: Session = Depends(get_db)
):

    user = signup(
        db,
        request.username,
        request.password
    )

    if user is None:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    return {
        "message": "User created successfully"
    }