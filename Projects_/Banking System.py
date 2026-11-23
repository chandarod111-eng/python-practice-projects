#  || Banking Management System||


accounts = {
    "A101": {"owner": "Sita", "balance": 5000},
    "A102": {"owner": "Ram", "balance": 200},
}


def open_account(accounts, acc_id, owner):
    if acc_id == "" or owner == "":
        return "Account id and owner cannot be empty."
    if acc_id in accounts:
        return "Account id already exists."
    accounts[acc_id] = {"owner": owner, "balance": 0}
    return None


def deposit(accounts, acc_id, amount):
    if acc_id not in accounts:
        return "Account not found."
    if amount <= 0:
        return "Amount must be greater than zero."
    accounts[acc_id]["balance"] += amount
    return None


def withdraw(accounts, acc_id, amount):
    if acc_id not in accounts:
        return "Account not found."
    if amount <= 0:
        return "Amount must be greater than zero."
    if accounts[acc_id]["balance"] < amount:
        return "Insufficient funds."
    accounts[acc_id]["balance"] -= amount
    return None


def transfer(accounts, from_id, to_id, amount):
    
    if from_id not in accounts:
        return "Sender account not found."
    if to_id not in accounts:
        return "Receiver account not found."
    if from_id == to_id:
        return "Cannot transfer to the same account."
    if amount <= 0:
        return "Amount must be greater than zero."
    if accounts[from_id]["balance"] < amount:
        return "Insufficient funds."

    accounts[from_id]["balance"] -= amount
    accounts[to_id]["balance"] += amount
    return None


def show_accounts(accounts):
    if not accounts:
        print("No accounts yet.")
        return
    for acc_id, info in accounts.items():
        print(f"{acc_id} | {info['owner']} | balance: {info['balance']}")


def ask_amount():
    text = input("Amount: ").strip()
    try:
        return int(text)
    except ValueError:
        print("Amount must be a whole number.")
        return None


def report(error, success_message):
    if error is None:
        print(success_message)
    else:
        print(error)


def main():
    while True:
        print("\n1. Open account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer")
        print("5. Show all accounts")
        print("6. Quit")
        choice = input("Choose: ").strip()

        if choice == "1":
            acc_id = input("New account id: ").strip()
            owner = input("Owner name: ").strip()
            report(open_account(accounts, acc_id, owner), "Account opened.")

        elif choice == "2":
            acc_id = input("Account id: ").strip()
            amount = ask_amount()
            if amount is not None:
                report(deposit(accounts, acc_id, amount), "Deposit successful.")

        elif choice == "3":
            acc_id = input("Account id: ").strip()
            amount = ask_amount()
            if amount is not None:
                report(withdraw(accounts, acc_id, amount), "Withdrawal successful.")

        elif choice == "4":
            from_id = input("From account id: ").strip()
            to_id = input("To account id: ").strip()
            amount = ask_amount()
            if amount is not None:
                report(transfer(accounts, from_id, to_id, amount), "Transfer successful.")

        elif choice == "5":
            show_accounts(accounts)

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1 to 6.")


main()