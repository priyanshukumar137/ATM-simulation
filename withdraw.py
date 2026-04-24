def withdraw(balance, transactions):
    amount = float(input("Enter amount to withdraw: ₹"))

    if amount <= 0:
        print("❌ Invalid amount!")
    elif amount > balance:
        print("❌ Insufficient balance!")
    else:
        balance -= amount
        transactions.append(f"Withdrawn: ₹{amount}")
        print(f"✅ ₹{amount} withdrawn successfully.")

    return balance
