from pwdlib import PasswordHash

import os
import jwt
from datetime import datetime,timedelta,timezone
from dotenv import load_dotenv



password_hash = PasswordHash.recommended()

def hash_password (password:str)->str :
  return password_hash.hash(password)

def verify_password(plain_password:str,hashed_password:str) -> bool:
  return password_hash.verify(plain_password,hashed_password)


load_dotenv()

JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM")

ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES",30))

if not JWT_SECRET_KEY:
  raise ValueError("JWT secret key missing")

def create_access_token(data : dict) -> str :
  payload = data.copy()
  expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

  payload.update({"exp":expire})
  token = jwt.encode(payload,JWT_SECRET_KEY,algorithm=JWT_ALGORITHM)

  return token



