from fastapi import APIRouter, Request, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from typing import Annotated
from fastapi import Depends

from pymongo.errors import DuplicateKeyError

from core.security import (
    hash_password,
    verify_password,
    create_access_token
)

from dependencies.auth import get_current_user
from schemas.user import UserRegister


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register", status_code=201)
async def register_user(user: UserRegister, request: Request):

    db = request.app.state.db

    user_data = {
        "name": user.name,
        "email": user.email,
        "hashed_password": hash_password(user.password),
        "role": "user"
    }

    try:
        result = await db.users.insert_one(user_data)

    except DuplicateKeyError:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    return {
        "message": "Registration successful",
        "id": str(result.inserted_id)
    }


@router.post("/login")
async def login_user(
    request: Request,
    form_data: Annotated[
        OAuth2PasswordRequestForm,
        Depends()
    ]
):

    db = request.app.state.db

    user = await db.users.find_one({
        "email": form_data.username
    })

    if not user or not verify_password(
        form_data.password,
        user["hashed_password"]
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    access_token = create_access_token({
        "sub": str(user["_id"])
    })

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


@router.get("/me")
async def get_my_profile(
    current_user: Annotated[
        dict,
        Depends(get_current_user)
    ]
):

    return {
        "id": str(current_user["_id"]),
        "name": current_user["name"],
        "email": current_user["email"],
        "role": current_user["role"]
    }