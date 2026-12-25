from fastapi import FastAPI, HTTPException,status

app = FastAPI(
  title = 'my first app of fast api',
  description = 'Learning python development',
  version = "1.0.0"
)

@app.get("/")
def home():
  return {"message":"Welcome to fast api"}

@app.get("/about")
def about():
  return {  "name": "hhh",
        "role": "Backend Developer",
        "goal": "Applied AI Engineer"}

@app.get("/users")
def get_users():
    return {"message": "Get all users"}


@app.post("/users")
def create_user():
    return {"message": "Create user"}


@app.put("/users/{user_id}")
def update_user(user_id: int):
    return {"message": f"Update user {user_id}"}


@app.patch("/users/{user_id}")
def partial_update_user(user_id: int):
    return {"message": f"Partially update user {user_id}"}


@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    return {"message": f"Delete user {user_id}"}


@app.get("/products")
def get_products( category: str = "all", limit: int = 10,  skip: int = 0):
    return {
        "category": category,
        "limit": limit,
        "skip": skip
    }    

products = [
    {"id": 1, "name": "MacBook", "price": 120000},
    {"id": 2, "name": "iPhone", "price": 80000},
    {"id": 3, "name": "Keyboard", "price": 3000},
     {"id": 2, "name": "iPhone15", "price": 80000},
]

@app.get("/product/{product_id}")
def get_product(product_id:int):
    for product in products:
        if product["id"] == product_id:
            return product

    raise HTTPException(
        status_code=404,
        details ="product not found"
    )


@app.get("/search-product/{searchTerm}")
def searchProduct(searchTerm:str):
   
    result = [
            product for product in products
            if searchTerm.lower() in product['name'].lower()

            # [expression for item in iterable if condition]
       ]
    return result

  
        
from pydantic import BaseModel, Field, EmailStr



class User(BaseModel):
    name : str = Field(min_length=2,max_length=5)
    email: EmailStr
    age : int = Field(ge=10,le=100)


class UserResponse(BaseModel):
    age: int
    name: str
    email: EmailStr  
    # message:str 


@app.post("/user",response_model=UserResponse)
def createUser(user:User):
    return {
        "age":user.age,
        "email":user.email,
        "name":user.name
    }