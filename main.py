from balance import display_balance
from deposit import deposit
from withdraw import withdraw
from statement import show_statement

balance = 1000
transactions = []

while True:
    print("\n====== 🏧 ATM Simulation ======")
    print("1. Display Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Statement")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        display_balance(balance)

    elif choice == '2':
        balance = deposit(balance, transactions)

    elif choice == '3':
        balance = withdraw(balance, transactions)

    elif choice == '4':
        show_statement(transactions)

    elif choice == '5':
        print("🙏 Thank you for using ATM!")
        break

    else:
        print("❌ Insufficient balanace")

        
