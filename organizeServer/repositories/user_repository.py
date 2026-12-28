from bson import ObjectId
from bson.errors import InvalidId

from pymongo.errors import DuplicateKeyError



class UserRepository:
  def __init__(self,collection) -> None:
    self.collection = collection

  async def create(self,user_data : dict):
    result  = await self.collection.insert_one(user_data)
    user_data["_id"] = str(result.inserted_id)
    return user_data

  async def find_by_email(self, email: str):
    return await self.collection.find_one({
        "email": email
    })

  async def find_all(self):

        cursor = self.collection.users.find({})

        users = []

        async for user in cursor:
            user["id"] = str(user.pop("_id"))
            users.append(user)

        return users

  async def find_by_id(self,user_id:str):
     try:
        object_id = ObjectId(user_id)
     except (InvalidId,TypeError):
        return None

     user = await self.collection.users.find_one({"_id":object_id})
     if user:
            user["id"] = str(user.pop("_id"))

     return user

