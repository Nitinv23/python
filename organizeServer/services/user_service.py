from repositories.user_repository import UserRepository
from core.security import hash_password
from core.logger import logger


class UserService:
  def __init__(self,repository:UserRepository) -> None:
    self.repository = repository


  async def register_user(self, user_data:dict):
    logger.info("Fetching users")
    existing_user = await self.repository.find_by_email(user_data["email"])  

    if existing_user:
      raise ValueError("Email already exists.")

    user_data["hashed_password"] = hash_password(
            user_data.pop("password")
        )

    return await self.repository.create(user_data)

  async def get_all_users(self):
    return  await self.repository.find_all()


  async def get_user_by_user_id(self,user_id:str):
    return await self.repository.find_by_id(user_id)