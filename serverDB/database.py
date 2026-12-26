import os
from dotenv import load_dotenv
from pymongo import AsyncMongoClient

load_dotenv()


MONGODB_URL = os.getenv("MONGO_URL");

if not MONGODB_URL:
  raise ValueError("Mongo db url does not exists.")

client = AsyncMongoClient(MONGODB_URL)
database = client["fastapi_learning"]


users_collection = database["users"]