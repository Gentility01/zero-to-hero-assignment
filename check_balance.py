def check_balance(users):
    phone_number = input("Enter your phone number \n")
    if phone_number not in users:
        print("User not found. Please create an account first.")
        return
    user = users[phone_number]
    print(f"Balance for {user["username"]} ({phone_number}): # {user["balance"]}")
    print(f"Data balance: {user["data"]}")