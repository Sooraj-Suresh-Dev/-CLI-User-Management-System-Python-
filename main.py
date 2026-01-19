
import hashlib
import getpass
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
        admin_username = input("Enter the admin username: ").strip()
        admin_password = getpass.getpass("Enter the password: ").strip()
        admin_hash_password=hashlib.sha256(admin_password.encode()).hexdigest()

        if not admin_username or not admin_password:
            print("\nUsername and password cannot be empty!!\n")
            continue

        admin_details={ 
            "username":admin_username,
            "password":admin_hash_password,
            "role":"admin"
        }
        user_data["users"].append(admin_details)
        save_users(user_data)
        print("\n First admin account created!!\n")
        break
    
def user_login(user_data):
    while True:
        user_username = input("Enter the username: ").strip()
        user_password = getpass.getpass("Enter the password: ").strip()
        user_hash_password = hashlib.sha256(user_password.encode()).hexdigest()
        if not user_username or not user_password:
            print("\nUsername and password cannot be empty!!\n")
            continue
        user=authentication(user_username,user_hash_password,user_data)
        if user:
            print(f"\nLogin successful...\n\nWelcome {user["username"]}")
            return user
        else:
            print("\nInvalid username or password\n")
            break
    
def authentication(user_username,user_hash_password,user_data):
    found_user =None
    for user in user_data["users"]:
        if user["username"]==user_username:
            if user ["password"]== user_hash_password:
                 found_user=user
                 return found_user
            else: 
                return None
    return None

def admin_menu(current_user): 
    while True:
        print("\n \n 1.   Create User \n 2.   View all users \n 3.   Update user \n 4.   Delete user \n 5.   Logout\n")
        admin_menu_choice=input("Enter your choice: ")
        if not admin_menu_choice.isdigit():
            print("Invalid input! Please enter a number.")
            continue
        if admin_menu_choice==5:
            current_user=None
            return current_user
        break

def user_menu(current_user): 
    while True:
        print("\n \n 1.   View profile \n 2.   Change password \n 3.   Logout \n")
        user_menu_choice=input("Enter your choice: ")
        if not user_menu_choice.isdigit():
            print("Invalid input! Please enter a number.")
            continue
        if user_menu_choice==3:
            current_user=None
            return current_user
        break


def main():
    print("\nWelcome to CLI User Managment System")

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
            print("Login selected\n\n")
            current_user=user_login(user_data)
            if current_user is not None:
                if current_user["role"]=="admin":
                    current_user=admin_menu(current_user)
                elif current_user["role"]=="user":
                    current_user=user_menu(current_user)
        elif choice == 2:
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1 or 2 !")
            


if __name__ == "__main__":
    main()