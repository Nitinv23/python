from typing import Optional

from pymongo import AsyncMongoClient
from core.config import settings

class MongoDb:
 client: Optional[AsyncMongoClient] = None
 database = None


 @classmethod
 async def connect(cls):
    cls.client = AsyncMongoClient(settings.mongodb_url)

    await cls.client.admin.command("ping")
    cls.database = cls.client["fastapi_learning"]
    await cls.database.get_collection("users").create_index("email",unique=True)
    print("Mongo Connected")


 @classmethod
 async def close(cls):
    if cls.client:
      await cls.client.close()
      cls.client = None
      cls.database = None

      print("MongoDB connection closed!")  