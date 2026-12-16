print("=========================")
print(" WELCOME TO MONEYMATE 💰")
print("=========================")



print(" ")
print("1. Add Income")
print("2. Add Expense")
print("3. View Transactions")
print("4. Search Transactions")
print("5. Update Transactions")
print("6. Delete Transactions")
print("7. View Balance")
print("8. Exit")
print(" ")


transactions = [
    {
        "id" : 301,
        "type" : "Income",
        "amount" : 30000
    },
    {
        "id" : 302,
        "type" : "Expense",
        "amount" : 16122
    },
    {
        "id" : 303,
        "type" : "Income",
        "amount" : 71653
    },
    {
        "id" : 304,
        "type" : "Expense",
        "amount" : 78511
    },
    {
        "id" : 305,
        "type" : "Income",
        "amount" : 53611
    },
    {
        "id" : 306,
        "type" : "Expense",
        "amount" : 21613
    },
    {
        "id" : 307,
        "type" : "Income",
        "amount" : 16186
    },
    {
        "id" : 308,
        "type" : "Expense",
        "amount" : 16694
    },
    {
        "id" : 309,
        "type" : "Income",
        "amount" : 68411
    }
]



while True:

    choice = input("Enter your choice : ")
    print(" ")

    if choice == "1":
        unique_id = transactions[-1]["id"]+1
        id = int(input("Enter new ID to add : "))
        type = input("Enter the Type : ")
        amount = float(input("Enter an amount to add : "))

        new_transactions = {
            "id" : id, 
            "type" : type,
            "amount" : amount
        }


        print("New Transaction : ", new_transactions)

        transactions.append(new_transactions)  
       



    elif choice == "2":
        expense = float(input("Enter an amount to spend : "))
        print("Expense Amount : ", expense)



    elif choice == "3":
        print("=========VIEW TRANSACTIONS=========")

        if not transactions:
            print("No Transactions Found.")
        else:
            for trans in transactions:
                print("ID:", trans["id"])
                print("TYPE:", trans.get("type", "NOT AVAILABLE"))
                print("AMOUNT:", trans.get("amount", "NOT AVAILABLE"))
                print()



    elif choice == "4":
        search = input("Enter transaction category to search : ")
        print("Searching for", search)



    elif choice == "5":
        update = int(input("Enter transaction ID to update : "))
        new = float(input("Enter new amount : "))
        print("Transaction updated successfully✅")



    elif choice == "6":
        delete = int(input("Enter transaction ID to delete : "))
        print("Transaction Deleted Successfully✅")



    elif choice == "7":
        print("-----Account Balance-----")
        total_income = float(input("Total Income : "))
        total_expenses = float(input("Total Expenses : "))
        balance = (total_income - total_expenses)
        print("Total Balance : ", balance)



    elif choice == "8":
        print("Thankyou for using MoneyMate💰")
        print("Goodbye 😊")
        break



    else:
        print("Invalid choice! Please try again.")