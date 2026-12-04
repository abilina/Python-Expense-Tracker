
# Personal Expense Tracker

expenses = []

while True:
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Expense name: ")
        amount = float(input("Enter amount: $"))
        expenses.append((name, amount))
        print("Expense added successfully!")

    elif choice == "2":
        for name, amount in expenses:
            print(f"{name}: ${amount:.2f}")

    elif choice == "3":
        total = sum(amount for name, amount in expenses)
        print(f"Total Expenses: ${total:.2f}")

    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice. Try again.")
