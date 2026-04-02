from manager import ExpenseManager


def main():
    manager = ExpenseManager()

    while True:
        print("====== EXPENSE MANAGER ======")
        print("1. View Expenses")
        print("2. Add Expense")
        print("3. Show Total")
        print("4. Filter by Category")
        print("5. Delete Expense")
        print("6. Monthly Summary")
        print("7. Category Breakdown")
        print("8. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            manager.view_expenses()
        elif choice == "2":
            manager.add_expense()
        elif choice == "3":
            manager.show_total()
        elif choice == "4":
            manager.filter_by_category()
        elif choice == "5":
            manager.delete_expense()
        elif choice == "6":
            manager.monthly_summary()
        elif choice == "7":
            manager.category_summary()
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.\n")


if __name__ == "__main__":
    main()