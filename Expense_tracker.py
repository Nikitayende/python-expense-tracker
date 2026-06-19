
expenses = []

while True:

    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Expense")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        name = input("Enter Expense Name: ")
        amount = float(input("Enter Amount: "))

        expense = {
            "name": name,
            "amount": amount
        }

        expenses.append(expense)

        print("Expense Added Successfully!")

    elif choice == "2":

        if len(expenses) == 0:
            print("No Expenses Found")

        else:

            print("\nAll Expenses")

            for expense in expenses:

                print("Expense:", expense["name"])
                print("Amount: ₹", expense["amount"])
                print("------------------")

    elif choice == "3":

        total = 0

        for expense in expenses:

            total += expense["amount"]

        print("Total Expense: ₹", total)

    elif choice == "4":

        print("Thank You!")
        break

    else:

        print("Invalid Choice")

