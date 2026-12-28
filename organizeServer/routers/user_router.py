from fastapi import APIRouter,Depends
from services.user_service import UserService
from dependencies.common import get_user_service


router = APIRouter(
  prefix="/users",
  tags=["Users"]
)

@router.get("/")
async def get_users(service:UserService= Depends(get_user_service)):
  return await service.get_all_users()

@router.get("/{user_id}")
async def get_user_by_user_id(user_id:str,service:UserService=Depends(get_user_service)):
  return await service.get_user_by_user_id(user_id)
