expenses = []

while True:
    print("\nExpense Tracker")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")

        expenses.append({
            "amount": amount,
            "category": category
        })

        print("Expense added successfully!")

    elif choice == "2":
        print("\nExpenses:")
        for expense in expenses:
            print(f"{expense['category']} - ₹{expense['amount']}")

    elif choice == "3":
        total = sum(expense["amount"] for expense in expenses)
        print(f"Total Expenses: ₹{total}")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
