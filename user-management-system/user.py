class User:
  def __init__(self,user_id,name,email,age):
    self.user_id = user_id
    self.name = name
    self.age = age
    self.email = email

  def to_dict(self):
    return {
      "name":self.name,
      "user_id":self.user_id,
      "email" : self.email,
      "age":self.age
    }  


  @classmethod 
  def from_dict(cls,data):
    return cls(
      data["user_id"],
      data["name"],
      data["age"],
      data["email"]
    )  

  def __str__(self):
    return f"name = {self.name}, age = {self.age}, email = {self.email}, user_id = {self.user_id}"