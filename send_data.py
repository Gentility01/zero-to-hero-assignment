from users import get_or_create_user

def send_data(users):
    sender = input("Enter your phone number: ")
    if sender not in users:
        print("Sender not found")
        print("Please create account \n")
        get_or_create_user(users)
    
    recipient = input("Enter the recipient's phone number: ")
    if recipient not in users:
        print("Recipient not found")
        return
    elif recipient == sender:
        print("You cannot send data to yourself.")
        return
    
    network_options = {
        "1": "MTN",
        "2": "GLO",
        "3": "Airtel",
        "4": "9mobile"
    }
    
    data_options = {
        "1": "100",
        "2": "200",
        "3": "500",
        "4": "1000",
        "5": "2000"
    }
    
    network_choice = input(
        "Enter your network choice (1. MTN, 2. GLO, 3. Airtel, 4. 9mobile): "
    )
    
    data_choice = input(
        """
        Enter the amount of data to send:
        1. #100 (100MB)
        2. #200 (200MB)
        3. #300 (500MB)
        4. #400 (1GB)
        5. #500 (2GB)
        Enter your choice (1-5):
        """
    )
    
    if users[sender]["balance"] < int(data_options.get(data_choice, 0)):
        print("Insufficient balance.")
        return
    
    network = network_options.get(network_choice)
    data_amount = data_options.get(data_choice)
    
    users[sender]["balance"] -= int(data_amount)
    users[recipient]["data"] = f"{data_amount}MB"
    print(f"Successfully sent {data_amount}MB of data to {recipient} on {network}.")
    