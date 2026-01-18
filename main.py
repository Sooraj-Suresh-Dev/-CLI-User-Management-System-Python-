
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
        else:
            auth=authentication(user_username,user_hash_password,user_data)
            if not auth[0]==None and not auth[1]==None:
                break
    
def authentication(user_username,user_hash_password,user_data):
    found_user =None
    found_password = None
    for user in user_data["users"]:
        if user["username"]==user_username:
            found_user=user["username"]
    for pasw in user_data["users"]:
        if pasw ["password"]== user_hash_password:
            found_password=pasw["password"]
            
    if found_user==None:
        print("\n Username not found! \n Enter valid username\n")
    elif found_password==None:
        print("\n Password dos'nt match! \n Enter valid password\n")
    else:
        print(f"\n Welcome {found_user} ")       
    return found_user,found_password
            
    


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
            entered_user=user_login(user_data)
            
        elif choice == 2:
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1 or 2 !")



if __name__ == "__main__":
    main()