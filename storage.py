import json
import os 

filename="users.json"

def load_user():
    if not os.path.exists(filename):
        return {"users":[]}

    if os.path.exists(filename):
        with open(filename,"r")as file:
            try:
                profile=json.load(file)
                return profile
            except json.JSONDecodeError:
                return {"users": []}
    

def save_users(user_data):
    with open(filename,"w")as file:
        json.dump(user_data,file,indent=4)




