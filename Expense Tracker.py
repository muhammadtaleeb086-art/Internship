expenses = []  # List of dictionaries to store each expense
categories = ('Food', 'Transport', 'Bills', 'Shopping', 'Others')
payment_modes = set()


def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input(f"Enter category {categories}: ")
    if category not in categories:
        print("Invalid category.")
        return
    amount = float(input("Enter amount spent: "))
    note = input("Enter note (e.g. Starbucks, Uber): ")
    mode = input("Payment mode (Cash/Card/UPI): ")

    payment_modes.add(mode)

    expenses.append({
        'date': date,
        'category': category,
        'amount': amount,
        'note': note,
        'mode': mode
    })
    print("Expense recorded!\n")


def view_expenses():
    if not expenses:
        print("No expenses recorded yet.\n")
        return
    for exp in expenses:
        print(
            f"{exp['date']} | ₹{exp['amount']} | {exp['category']} | {exp['note']} | {exp['mode']}")


def total_by_category():
    totals = {}
    for exp in expenses:
        totals[exp['category']] = totals.get(
            exp['category'], 0) + exp['amount']
    print("\n--- Expense by Category ---")
    for cat, total in totals.items():
        print(f"{cat}: ₹{total}")


def total_spent():
    total = sum(exp['amount'] for exp in expenses)
    print(f"\nTotal spent: ₹{total}\n")


def main():
    while True:
        print("\n1. Add Expense\n2. View All Expenses\n3. Total by Category\n4. Total Spent\n5. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            total_by_category()
        elif choice == '4':
            total_spent()
        elif choice == '5':
            print("Exiting the Expense Tracker.")
            break
        else:
            print("Invalid option.\n")


main()
