from typing import Optional

from pydantic import BaseModel, EmailStr, Field, ConfigDict


# Registration request
class UserRegister(BaseModel):

    name: str = Field(
        min_length=2,
        max_length=50
    )

    email: EmailStr

    password: str = Field(
        min_length=8
    )


# Login response
class TokenResponse(BaseModel):

    access_token: str

    token_type: str = "bearer"


# User response
class UserResponse(BaseModel):

    id: str

    name: str

    email: EmailStr

    role: str = "user"

    model_config = ConfigDict(
        extra="ignore"
    )


# Update user request
class UserUpdate(BaseModel):

    name: Optional[str]= Field(
        default=None,
        min_length=2,
        max_length=50
    )

    email: Optional[EmailStr]  = None