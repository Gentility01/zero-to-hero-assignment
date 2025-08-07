def get_or_create_user(users):
    phone = input("Enter your phone number: ")
    if phone not in users:
        name = input("Please enter your name \n")
        choice = input("Enter your choice (1. MTN, 2. GLO, 3. Airtel, 4. 9mobile): ")
        if choice not in ["1", "2", "3", "4"]:
            print("Invalid number")
        else:
            if choice == "1":
                network = "MTN"
            elif choice == "2":
                network = "GLO"
            elif choice == "3":
                network = "Airtel"
            elif choice == "4":
                network = "9mobile"
        users[phone] = {"username":name, "network": network, "balance":0, "data":"0MB" }
    return users[phone]





