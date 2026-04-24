def show_statement(transactions):
    print("\n📄 Transaction Statement:")

    if not transactions:
        print("No transactions yet.")
    else:
        for i, t in enumerate(transactions, 1):
            print(f"{i}. {t}")