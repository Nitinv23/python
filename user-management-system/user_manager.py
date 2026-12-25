from user import User
from storage import load_users,save_users
from decorators import log_execution


class UserManager:
  def __init__(self):
    self.users=[
      User.from_dict(data)
      for data in load_users()
    ]

  @log_execution
  def add_user(self,name,email,age):
    if any(user.email == email for user in self.users)  :
      raise ValueError("email already exists")
   
    user_id = max((user.user_id for user in self.users),default=0)+1;
    user = User(user_id,name,email,age)
    self.users.append(user)
    self.save()
    print("User added successfully");


  def save(self):
    data = [user.to_dict() for user in self.users]
    save_users(data)

  def display_users(self):
    if not self.users :
      print("No Users found")
      return

    for user in self.users:
      print(user)

  def search_user(self,email):
    for user in self.users:
      if(user.email == email):
        return user

    return None

  @log_execution
  def delete_user(self, email):

      user = self.search_user(email)

      if user is None:
          print("User not found")
          return

      self.users.remove(user)

      self.save()

      print("User deleted successfully!")  


  def get_users(self):

        for user in self.users:
            yield user