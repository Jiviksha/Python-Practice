expenses = []

def add_expense():
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))

    expense = {
        "category": category,
        "amount": amount
    }

    expenses.append(expense)
    print("Expense added successfully!\n")


def view_expenses():
    if not expenses:
        print("No expenses recorded.\n")
    else:
        print("\n--- All Expenses ---")
        for expense in expenses:
            print(f"Category: {expense['category']}")
            print(f"Amount: ₹{expense['amount']}\n")


def total_expenses():
    total = sum(expense["amount"] for expense in expenses)
    print(f"Total Expenses: ₹{total:.2f}\n")


def category_summary():
    if not expenses:
        print("No expenses recorded.\n")
        return

    summary = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in summary:
            summary[category] += amount
        else:
            summary[category] = amount

    print("\n--- Category-wise Summary ---")
    for category, amount in summary.items():
        print(f"{category}: ₹{amount:.2f}")

    print()


while True:
    print("===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Category-wise Summary")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
        category_summary()

    elif choice == "5":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice. Try again.\n")
