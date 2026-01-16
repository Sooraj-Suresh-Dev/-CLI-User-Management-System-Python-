
import hashlib
from storage import load_user,save_users

def menu():
    print("\n===== USER MANAGMENT SYSTEM =====")
    print("1. Login\n"
          "2. Exit\n"
          "-------------------\n")
    
def admin_creation(user_data):
    if user_data["users"]:
        return 
    print("\n===== First time setup. Create Admiin!! =====\n")
    while True:
        admin_username = input("Enter the admin username: ")
        admin_password = input("Enter the password: ")
        admin_hash_password=hashlib.sha256(admin_password.encode()).hexdigest()

        if not admin_username and not admin_password:
            print("\nUsername and password cannot be empty!!\n")
            continue

        admin_details={
            "username":[admin_username],
            "password":[admin_hash_password],
            "role":["admin"]
        }
        user_data["users"].append(admin_details)
        save_users(user_data)
        print("\n First admin account created!!\n")
        break

def main():
    print("Welcome to CLI User Managment System")

    user_data=load_user()
    admin_creation(user_data)

    while True:
        menu()
        choice=input("Enter your choice: ")

        if not choice.isdigit():
            print("Invalid input! Please enter a number.")
            continue
        choice = int(choice)

        if choice == 1 :
            print("Login selected ")
        elif choice == 2:
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1 or 2 !")



if __name__ == "__main__":
    main()