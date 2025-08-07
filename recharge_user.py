from users import get_or_create_user


def recharge(users):
    user = get_or_create_user(users)
    try:
        amount = int(input("Enter the amount: "))
        user["balance"] += amount
    except ValueError:
        print("Invalid amount. Please enter a numeric value.")
        return
