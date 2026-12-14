expenses = {}

print("====== EXPENSE TRACKER ======")

while True:
    print("\n1. Add Expense")
    print("2. View Summary")
    print("3. Exit")
    choice = input("Choose (1-3): ")

    if choice == "1":
        cat = input("Category: ").strip().title()
        amt = float(input("Amount: "))
        expenses[cat] = expenses.get(cat, 0) + amt
        print(f"Added {amt:.2f} to {cat}")

    elif choice == "2":
        total = sum(expenses.values())
        top = max(expenses, key=expenses.get)

        print("\n------ SUMMARY ------")
        for cat, amt in expenses.items():
            pct = (amt / total) * 100
            print(f"{cat:<12} : {amt:>7.2f} ({pct:.1f}%)")
        print("-" * 21)
        print(f"{'Total':<12} : {total:>7.2f}")
        print(f"Top Category : {top}")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")