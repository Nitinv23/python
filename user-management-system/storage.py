import json
import os

FILE_NAME = 'users.json'

def load_users():
  if not os.path.exists(FILE_NAME):
    return []

  try: 
    with open(FILE_NAME,"r") as file:
      return json.load(file)

  except json.JSONDecodeError:
    print("Invalid json file")
    return []


def save_users(users):
  with open(FILE_NAME,"w") as file:
    json.dump(users,file,indent=4)  