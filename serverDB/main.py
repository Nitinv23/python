from contextlib import asynccontextmanager
from typing import Optional
from bson import ObjectId
from fastapi import FastAPI, HTTPException, Request,Depends,status
from database import client, database
from pydantic import BaseModel, Field
from schema.users import UserCreate,UserUpdate,TokenResponse,UserResponse
from typing import Annotated
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm
from pymongo.errors import DuplicateKeyError
from security import hash_password,verify_password,create_access_token, JWT_ALGORITHM, JWT_SECRET_KEY
import jwt
from jwt.exceptions import InvalidTokenError
from bson.errors import InvalidId
    


@asynccontextmanager
async def lifespan(app:FastAPI):
  await client.admin.command("Ping")
  print("Mongo Connected successfully")
  await database.users.create_index(
        "email",
        unique=True
    )
  app.state.db = database
  yield

  await client.close()
  print("Mongo Connected successfully.")

app = FastAPI(lifespan=lifespan)

@app.get("/")
async def home():
  return {"message":"Mongo app running"}

@app.get("/health")
async def health():
    await app.state.db.command("ping")
    return {"database": "connected"}


@app.post("/users")
async def create_user(user: UserCreate,request:Request):
   db = request.app.state.db
   existing_user = await db.users.find_one({
      "email":user.email
   })   
   if existing_user:
      raise HTTPException(
          status_code=409,
          detail="User already exists"
      )
   user_data = user.model_dump()
   result = await db.users.insert_one(user_data)
   user_data["_id"] = str(user_data["_id"])

   return {
        "message": "User created successfully",
        "id": str(result.inserted_id),
        "user": user_data
    } 

@app.get("/users")
async def get_user(email:str,request:Request):
   db = request.app.state.db
   user = await db.users.find_one({"email":email})

   if not user:
      raise ValueError({"message":"User Does not exists."})

   user["_id"] = str(user["_id"])
   return {
      "message":"User fetched successfully.",
      "user":user
   }

@app.delete("/users/{user_id}")
async def delete_user(user_id: str, request: Request):

    db = request.app.state.db

    try:
        object_id = ObjectId(user_id)
    except ( TypeError):
        raise HTTPException(
            status_code=400,
            detail="Invalid user ID"
        )

    result = await db.users.delete_one({
        "_id": object_id
    })

    if result.deleted_count == 0:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "message": "User deleted successfully"
    }

@app.get("/users")
async def get_users(
    request: Request,
    min_age: Optional[int] = None,
    max_age: Optional[int]= None,
    name: Optional[str]  = None
):

    db = request.app.state.db

    filters = {}

    if min_age is not None or max_age is not None:
        filters["age"] = {}

        if min_age is not None:
            filters["age"]["$gte"] = min_age

        if max_age is not None:
            filters["age"]["$lte"] = max_age

    if name:
        filters["name"] = {
            "$regex": name,
            "$options": "i"
        }

    cursor = db.users.find(filters)

    users = []

    async for user in cursor:
        user["id"] = str(user.pop("_id"))
        users.append(user)

    return users



oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="user/login"
)

@app.post("/user/register",status_code=201)
async def register_user(user:UserCreate,request:Request):
    db = request.app.state.db
    user_data = {
        "name": user.name,
        "email": user.email,
        "hashed_password": hash_password(user.password),
        "role": "user",
        "age" :25
    }
    try :
        result = await db.users.insert_one(user_data)
    except DuplicateKeyError:
        raise HTTPException(
            status_code=400,
            detail="Error duplicate key error"
        )    
   
    return {
        "message":"User Created Successfully",
        "user_id": str(result.inserted_id)
    }

@app.post("/user/login",response_model=TokenResponse)
async def login(request:Request,form_data : Annotated[OAuth2PasswordRequestForm,Depends()]):
   db = request.app.state.db
   user = await db.users.find_one({"email":form_data.username})

   if not user :
       raise HTTPException(
           status_code=404,
           detail="User does not exists."
       )

   if not user.get("hashed_password"):
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail = "Password not found login"
   )

   
   is_valid = verify_password(form_data.password,user["hashed_password"])

   if not is_valid:
       raise HTTPException(
           status_code=status.HTTP_401_UNAUTHORIZED,
           detail = "UnAuthorised login"
       )

   access_token = create_access_token({
       "sub" : str(user["_id"])
   })
   return {
        "access_token": access_token,
        "token_type": "bearer"
    }
   



async def get_current_user(token : Annotated[str,Depends(oauth2_scheme)],request:Request):
    try:
        if JWT_ALGORITHM is None:
         raise RuntimeError("JWT_ALGORITHM is not configured")
        payload = jwt.decode(token,JWT_SECRET_KEY,algorithms=[JWT_ALGORITHM])
        print(f"payload={payload}")
        user_id = payload.get("sub")
        if not user_id :
           raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )
        object_id = ObjectId(user_id)
    except (InvalidTokenError,TypeError,InvalidId):
         raise HTTPException(
            status_code=401,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"}
        )    

    db = request.app.state.db
    user =  await db.users.find_one({"_id":object_id})
    if user is None:
        raise HTTPException(
            status_code= 404,
            detail="User Not Found"
        )

    return user

        
@app.get("/user/me")
async def get_my_profile(current_user : Annotated[dict,Depends(get_current_user)]):
    return {
        "id": str(current_user["_id"]),
        "name": current_user["name"],
        "email": current_user["email"],
        "role": current_user["role"]
    }


def require_admin(current_user : Annotated[dict,Depends(get_current_user)]):
    if(current_user.get('role')!='admin'):
        raise HTTPException(status_code=404,detail="Admin role required")

    return current_user   

@app.get("/admin/dashboard")
async def admin_dashboard(admin: Annotated[dict, Depends(require_admin)]):
    return {
        "message": "Welcome Admin",
        "email": admin["email"]
    }