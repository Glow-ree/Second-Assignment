# MINI BANKING SYSTEM

# Create account function
def create_account(name, initial_balance):

    account = {
        "name": name,
        "balance": initial_balance,
        "transactions": []
    }

    return account


# Perform transaction function
def perform_transaction(account, amount, transaction_type):

    date = input("Enter transaction date (DD/MM/YYYY): ")

    if transaction_type == "deposit":

        account["balance"] = account["balance"] + amount

        account["transactions"].append(
            (date, "Deposit", amount)
        )

        print("Deposit successful.")

    elif transaction_type == "withdraw":

        # Overdraft protection
        if amount > account["balance"]:
            print("Transaction failed.")
            print("Insufficient funds.")

        else:
            account["balance"] = account["balance"] - amount

            account["transactions"].append(
                (date, "Withdraw", amount)
            )

            print("Withdrawal successful.")

    else:
        print("Invalid transaction type.")


# Show transaction history function
def show_transaction_history(account):

    print("\nTRANSACTION HISTORY")
    print("-" * 50)

    if len(account["transactions"]) == 0:
        print("No transactions found.")

    else:
        print(f"{'Date':15} {'Type':15} {'Amount':10}")

        for transaction in account["transactions"]:

            date = transaction[0]
            trans_type = transaction[1]
            amount = transaction[2]

            print(f"{date:15} {trans_type:15} ₦{amount}")


# Monthly summary function
def monthly_summary(account):

    total_deposits = 0
    total_withdrawals = 0

    for transaction in account["transactions"]:

        trans_type = transaction[1]
        amount = transaction[2]

        if trans_type == "Deposit":
            total_deposits = total_deposits + amount

        elif trans_type == "Withdraw":
            total_withdrawals = total_withdrawals + amount

    print("\nMONTHLY SUMMARY")
    print("-" * 30)
    print("Account Name:", account["name"])
    print("Total Deposits:    ₦", total_deposits)
    print("Total Withdrawals: ₦", total_withdrawals)
    print("Final Balance:     ₦", account["balance"])


# ==================
# MAIN PROGRAM
# ==================

print("CREATE ACCOUNT")

name = input("Enter account holder name: ")
initial_balance = float(input("Enter initial balance: "))

account = create_account(name, initial_balance)

while True:

    print("\nMINI BANKING SYSTEM")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Show Transaction History")
    print("4. Monthly Summary")
    print("5. Check Balance")
    print("6. Exit")

    choice = input("Choose an option: ")

    if choice == "1":

        amount = float(input("Enter deposit amount: "))
        perform_transaction(account, amount, "deposit")

    elif choice == "2":

        amount = float(input("Enter withdrawal amount: "))
        perform_transaction(account, amount, "withdraw")

    elif choice == "3":

        show_transaction_history(account)

    elif choice == "4":

        monthly_summary(account)

    elif choice == "5":

        print("Current Balance: ₦", account["balance"])

    elif choice == "6":

        print("Thank you for using the banking system.")
        break

    else:

        print("Invalid choice. Try again.")