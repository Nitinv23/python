from user_manager import UserManager


def main():
  manager = UserManager()

  while True:
    print("\n===== USER MANAGEMENT SYSTEM =====")
    print("1. Add User")
    print("2. View Users")
    print("3. Search User")
    print("4. Delete User")
    print("5. Exit")

    choice = input("Enter Choice: ")

    try :
      if choice=='1':
          name = input("Enter name: ")
          email = input("Enter email: ")
          age = int(input("Enter age: "))

          if not name.strip() or not email.strip():
                    raise ValueError("Name and email cannot be empty")

          if age <= 0:
                    raise ValueError("Age must be positive")

          manager.add_user(name, email, age)
      elif choice == "2":

                manager.display_users()

      elif choice == "3":

                email = input("Enter email: ")

                user = manager.search_user(email)

                if user:
                    print(user)
                else:
                    print("User not found")

      elif choice == "4":

                email = input("Enter email: ")

                manager.delete_user(email)

      elif choice == "5":

                print("Exiting application...")
                break

      else:

                print("Invalid choice")

    except ValueError as error:
            print(f"Error: {error}")

    except Exception as error:
            print(f"Unexpected error: {error}")


if __name__ == "__main__":
    main()    
