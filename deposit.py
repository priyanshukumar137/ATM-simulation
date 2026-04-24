def deposit(balance, transactions):
    amount = float(input("Enter amount to deposit: ₹"))

    if amount > 0:
        balance += amount
        transactions.append(f"Deposited: ₹{amount}")
        print(f" ₹{amount} deposited successfully.")
    else:
        print("❌ Invalid amount!")

    return balance