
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

def admin_menu(current_user,user_data): 
    while True:
        print("\n \n 1.   Create User \n 2.   View all users \n 3.   Update user \n 4.   Delete user \n 5.   Logout\n")
        admin_menu_choice=input("Enter your choice: ")
        if not admin_menu_choice.isdigit():
            print("Invalid input! Please enter a number.")
            continue
        admin_menu_choice=int(admin_menu_choice)
        if admin_menu_choice==1:
            create_user(user_data)
            continue
        elif admin_menu_choice==2:
            view_all_users(user_data)
            continue
        elif admin_menu_choice==3:
            update_user(user_data)
            continue
        elif admin_menu_choice==4:
            delete_user(user_data,current_user)
            continue
        if admin_menu_choice==5:
            current_user=None
            return current_user
        break

def create_user(user_data):
    print("\nWelcome to user creation\n")
    while True:
        new_username=input("New username :").strip()
        new_password=getpass.getpass("Enter the password :").strip()
        new_hash_password=hashlib.sha256(new_password.encode()).hexdigest()
        
        if not new_username or not new_password:
            print("\nUsername and Password cannot be empty!!\n")
            continue  
        
        for users in user_data["users"]:
            if users["username"]==new_username:
                print("\nUsername exists...!!\n")
                break
        else:
            new_role = input("Enter role (admin/user): ").strip().lower()
            if new_role not in ("admin", "user"):
                print("Enter a valid role (admin/user)\n")
                continue
            new_user = {
                "username": new_username,
                "password": new_hash_password,
                "role": new_role
            }

            user_data["users"].append(new_user)
            save_users(user_data)
            print("\nNew user created successfully\n")
            break
    
def view_all_users(user_data):
    print("\nDisplay of all users: \n")
    for user in user_data["users"]:
        print(f"Username : {user['username']} | Role: { user['role']}")

def update_user(user_data):
    while True:
        search_user=input("\nEnter the username to update: ").strip()
        found_user=None
        for user in user_data["users"]:
            if user["username"]==search_user:
                found_user=user
                break
        if found_user is None:
            print("\nUser not found!!\n")
            continue
        print("\nUser found.\n")
        print(f"Username : {found_user['username']} | Role: { found_user['role']}\n-------------------------\n")
        print("1.   Update role \n2.   Update password \n3.   cancel \n")
        update_menu=input("Enter choice:")
        if not update_menu.isdigit():
            print("Invalid input! Please enter a choice")
            continue
        update_menu=int(update_menu)
        if update_menu==1:
            while True:
                role_update=input("\nEnter new role: ").strip().lower()
                if role_update not in ("admin", "user"):
                    print("\nEnter a valid role (admin/user)\n")
                    continue
                user["role"]=role_update
                save_users(user_data)
                print("\nRole updated successfully.\n")
                break
        elif update_menu==2:
             while True:
                pass_update=input("\nEnter new password: ").strip()
                if not pass_update:
                    print("\nPassword cannot be empty !!!\n")
                    continue
                pass_hash_update=hashlib.sha256(pass_update.encode()).hexdigest()
                user["password"]=pass_hash_update
                save_users(user_data)
                print("\nPassword updated successfully.\n")
                break
        elif update_menu==3:
            print("\nGoing back to Admin menu\n")
        break    

def delete_user(user_data,current_user):
    while True:
        search_user=input("\nEnter the username to delete: ").strip()
        found_user=None
        for user in user_data["users"]:
            if user["username"]==search_user:
                found_user=user
                break
        if found_user is None:
            print("\nUser not found!!\n")
            break
        print("\nUser found.\n")
        print(f"Username : {found_user['username']} | Role: { found_user['role']}\n-------------------------\n")
        current_rol=found_user["role"]
        admin_count=0   
        for role in user_data["users"]:
            if role["role"]=="admin":
                admin_count+=1
        if current_user["username"]==found_user["username"] or admin_count<=1:
            print("Cannot delete the last remaining admin.")
        else:
            while True:
                confirm_deletion=input("Are you sure ? (yes/no) \n")
                if confirm_deletion not in ("yes","no"):
                    print("\nInvalid credential.\n\n")
                    continue
                elif confirm_deletion=="yes":
                    user_data["users"].remove(found_user)
                    save_users(user_data)
                    print("\nUser Deleted Succesfully!!")
                    break
                elif confirm_deletion=="no":
                    print("User Deletion Canceled....")
                    break
            break
            
def user_menu(current_user,user_data): 
    while True:
        print("\n \n 1.   View profile \n 2.   Change password \n 3.   Logout \n")
        user_menu_choice=input("Enter your choice: ")
        if not user_menu_choice.isdigit():
            print("Invalid input! Please enter a number.")
            continue
        user_menu_choice=int(user_menu_choice)
        if user_menu_choice==1:
            view_profile(current_user)
            continue
        elif user_menu_choice==2:
            change_password(current_user,user_data)
            continue
        elif user_menu_choice==3:
            current_user=None
            return current_user
            break
        else:
            print("Invalid input!")
            continue
        break

def view_profile(current_user):
    print("------------------------------\n")
    print(f"\nUsername: {current_user["username"]} | Role: {current_user["role"]}")
    print("\n\n------------------------------\n")
    
def change_password(current_user,user_data):
    while True:
        new_password=getpass.getpass("Enter new Password: ").strip().lower()
        if new_password is None:
            print("\nPassword cannot be empty!!\n")
            continue
        new_hash_password=hashlib.sha256(new_password.encode()).hexdigest()
        for user in user_data["users"]:
            if user["username"]==current_user["username"]:
                pasw=user
                break
        user["password"]=new_hash_password
        save_users(user_data)
        print("\nPassword changed sucessfully!!\n")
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
                    current_user=admin_menu(current_user,user_data)
                elif current_user["role"]=="user":
                    current_user=user_menu(current_user,user_data)
        elif choice == 2:
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1 or 2 !")
            


if __name__ == "__main__":
    main()