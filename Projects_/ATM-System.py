balance = 250.0
transactions = []

def deposit_amount(balance, transactions):
    while True:
        amount = input("Deposit amount: ")
        if not amount:
            print("Empty!")
            continue
        try:
            deposit_input = float(amount)
        except ValueError:
            print("Not a number!")
            continue
        if deposit_input <= 0:
            print("Not valid! Must be greater than zero.")
            continue
            
        balance += deposit_input
        new_transaction = {
            "type": "deposit",
            "amount": deposit_input,
            "balance_after": balance
        }
        transactions.append(new_transaction)
        print(f"{deposit_input} deposited successfully.")
        return balance

def withdraw_amount(balance, transactions):
    while True:
        withdraw = input("Withdrawal amount: ")
        if not withdraw:
            print("Empty!")
            continue
        try:
            withdraw_input = float(withdraw)
        except ValueError:
            print("Not a number!")
            continue
        if withdraw_input <= 0:
            print("Not valid! Must be greater than zero.")
            continue
        if withdraw_input > balance:
            print("Not enough balance!")
            continue
            
        balance -= withdraw_input
        new_transaction = {
            "type": "withdraw",
            "amount": withdraw_input,
            "balance_after": balance
        }
        transactions.append(new_transaction)
        print(f"{withdraw_input} withdrawn successfully.")
        return balance

def show_balance(balance):
    print(f"Current balance: {balance}")
    return balance

def show_transaction_history(transactions):
    if not transactions:
        print("No transactions yet.")
        return
        
    for transaction in transactions:
        print(
            f"Type - {transaction['type']}\n"
            f"Amount - {transaction['amount']}\n"
            f"Balance after - {transaction['balance_after']}\n"
            f"{'-' * 20}"
        )

def show_summary(balance, transactions):
    total_transactions = 0
    total_deposited = 0.0
    total_withdrawn = 0.0
    largest_transaction = 0.0

    for t in transactions:
        total_transactions += 1
        
        if t["type"] == "deposit":
            total_deposited += t["amount"]
        elif t["type"] == "withdraw":
            total_withdrawn += t["amount"]
            
        if t["amount"] > largest_transaction:
            largest_transaction = t["amount"]

    print(f"Current balance: {balance}")
    print(f"Number of transactions: {total_transactions}")
    print(f"Total deposited: {total_deposited}")
    print(f"Total withdrawn: {total_withdrawn}")
    print(f"Largest single transaction: {largest_transaction}")


def main():
    global balance
    while True:
        print("\n[1] - Deposit")
        print("[2] - Withdraw")
        print("[3] - Show balance")
        print("[4] - Show transaction history")
        print("[5] - Show summary")
        print("[6] - Exit")
        choose = input("Enter your choice (1-6): ")
        
        if choose == "1":
            balance = deposit_amount(balance, transactions)
        elif choose == "2":
            balance = withdraw_amount(balance, transactions)
        elif choose == "3":
            show_balance(balance)
        elif choose == "4":
            show_transaction_history(transactions)
        elif choose == "5":
            show_summary(balance, transactions)
        elif choose == "6":
            print("Good bye..")
            break
        else:
            print("Invalid choice! Please choose between (1-6).")

if __name__ == "__main__":
    main()
