import json
import os

userfile = "users.json"


def load_users_info():
    if os.path.exists(userfile):
        try:
            with open(userfile, "r") as file:
                return json.load(file)
            if instance(data, dict):
                return data
        except json.JSONDecodeError:
            print("Error reading user data. Starting with an empty user list.")
    return {}
        
        
def save_users_info(users):
    with open(userfile, "w") as file:
        json.dump(users, file, indent=4)
       