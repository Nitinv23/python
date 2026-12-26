from pydantic import BaseModel,Field,EmailStr
from typing import Optional


class UserCreate(BaseModel):
  name : Optional[str]= Field(min_length=2,max_length=10)
  email : EmailStr
  age : Optional[int] = Field(gt=2,lt=100)
  password : str = Field(min_length=10,max_length=30)

class UserUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=2, max_length=50)
    email: Optional[EmailStr] = None
    age: Optional[int] =Field(default=None, gt=0, lt=120)  


class TokenResponse(BaseModel):
   access_token : str
   token_type : str    

class UserResponse(BaseModel):
    id: str
    name: str
    email: EmailStr   