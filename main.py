from recharge_user import recharge
# from send_airtime import send_airtime
from send_data import send_data
from check_balance import check_balance

from users_data import load_users_info, save_users_info
from users import get_or_create_user


def main():
    users = load_users_info()

    while True:
        print("\n== Recharge App ==")
        print("1. Recharge")
        print("2. Send Airtime")
        print("3. Send Data")
        print("4. Check Balance")
        print("5. Create Account")
        print("6. Exit")

        choice = input("Enter your choice (1-5): ")
        if choice == "1":
            recharge(users)
        # elif choice == "2":
        #     send_airtime(users)
        elif choice == "3":
            send_data(users)
        elif choice == "4":
            check_balance(users)
        # elif choice == "5":
        #     get_or_create_user(users)
            
        elif choice == "6":
            save_users_info(users)
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()