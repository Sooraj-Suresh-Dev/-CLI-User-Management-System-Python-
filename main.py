from storage import load_user,save_user

def menu():
    print("\n===== USER MANAGMENT SYSTEM =====")
    print("1. Login\n"
          "2. Exit\n"
          "-------------------\n")
    
def main():
    print("Welcome to CLI User Managment System")
    
    user_data=load_user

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