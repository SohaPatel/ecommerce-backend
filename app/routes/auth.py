from fastapi import APIRouter, HTTPException

from app.schemas.user import (
    UserCreate,
    UserLogin,
    TokenResponse,
    UserResponse
)

from app.services.auth_service import (
    register_user,
    login_user,
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

from app.schemas.user import UserResponse

@router.post(
    "/register",
    response_model=UserResponse
)

def register(user: UserCreate):
    try:
        return register_user(user)

    except HTTPException:
        raise
    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
    
@router.post(
    "/login",
    response_model=TokenResponse
)
def login(user: UserLogin):
    try:
        return login_user(
            email=user.email,
            password=user.password
        )

    except HTTPException:
        raise

    except ValueError as e:
        raise HTTPException(
            status_code=401,
            detail=str(e)
        )