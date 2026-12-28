from fastapi import Request,Depends
from repositories.user_repository import UserRepository
from services.user_service import UserService


def get_user_repository (request:Request):
  return UserRepository(request.app.state.db)

def get_user_service(repository : UserRepository=Depends(get_user_repository)):
  return UserService(repository)


  