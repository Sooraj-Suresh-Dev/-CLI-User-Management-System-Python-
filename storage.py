import json
import os 

filename="user.json"

def load_user():
    if not os.path.exists(filename):
        print("file not found")
        return {"user":[]}

    if os.path.exists(filename):
        print("file found")
        with open(filename,"r")as file:
            try:
                profile=json.load(file)
            except json.JSONDecodeError:
                return {"user": []}

def save_user(data):
    with open(filename,"w")as file:
        json.dump(data,file,indent=4)




