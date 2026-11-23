#  || Expense Tracker ||


expenses = []

while True:
    action = input("[1] - Add expense, [2] - Show expenses\n[3] - Show total per category, [4] - Delete expense\n[5] - Quit\nChoose action: ")

    if action == "1":
        category_input = input("Enter item name: ")

        amount = input("Enter amount of item: ")
        try:
            amount_input = float(amount)
        except ValueError:
            print("Invalid value! ")
            continue
        if amount_input <= 0:
            print("Invlaid amount!")
            continue
        add_expense = {
            "category": category_input,
            "amount": amount_input
        }
        expenses.append(add_expense)

    elif action == "2":
        for i in expenses:
            print(f"{i['category']} - ${['amount']}")

    elif action == "3":
        total_expense = 0
        for i in expenses:
            total_expense += i["amount"]
            print(f"Total Expense: {total_expense}")

    elif action == "4":
        if not expenses:
            print("No expenses to delete!")
            continue

        for index, item in enumerate(expenses, start=1):
            print(f"[{index}] {item['category']} - ${item['amount']:.2f}")

        try:
            choice = int(input("Enter the number to delete: "))
            if 1 <= choice <= len(expenses):
                deleted = expenses.pop(choice - 1)
                print(f"Deleted: {deleted['category']} - ${deleted['amount']:.2f}")
            else:
                print("Number out of range!")
        except ValueError:
            print("Please enter a valid number!")


    elif action == "5":
        print("Goodbye!")
        break

    else:
        print("Please choose a valid option (1-5).")





def add_expense(expenses):
    category = input("Category: ").strip().lower()
    if category == "":
        print("Category cannot be empty.")
        return

    amount_text = input("Amount: ").strip()
    try:
        amount = int(amount_text)
    except ValueError:
        print("Amount must be a whole number.")
        return

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    expenses.append({"category": category, "amount": amount})
    print("Expense added.")


def show_expenses(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    for number, expense in enumerate(expenses, start=1):
        print(f"{number}. {expense['category']} - {expense['amount']}")


def show_totals(expenses):
    if not expenses:
        print("No expenses yet.")
        return

    totals = {}
    for expense in expenses:
        category = expense["category"]
        if category in totals:
            totals[category] += expense["amount"]
        else:
            totals[category] = expense["amount"]

    for category, total in totals.items():
        print(f"{category}: {total}")
    print(f"Grand total: {sum(totals.values())}")


def delete_expense(expenses):
    if not expenses:
        print("No expenses to delete.")
        return

    show_expenses(expenses)
    choice = input("Number to delete: ").strip()
    try:
        number = int(choice)
    except ValueError:
        print("Please enter a valid number.")
        return

    if number < 1 or number > len(expenses):
        print(f"Enter a number between 1 and {len(expenses)}.")
        return

    removed = expenses.pop(number - 1)
    print(f"Deleted: {removed['category']} - {removed['amount']}")


def main():
    expenses = []
    while True:
        print("\n1. Add expense")
        print("2. Show expenses")
        print("3. Show total per category")
        print("4. Delete expense")
        print("5. Quit")
        choice = input("Choose: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_totals(expenses)
        elif choice == "4":
            delete_expense(expenses)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1 to 5.")
main()