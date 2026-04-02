import json
from models import Expense


class ExpenseManager:
    def __init__(self, filename="expenses.json"):
        self.filename = filename
        self.expenses = []
        self.load_from_file()

    # =============================
    # File Handling
    # =============================

    def load_from_file(self):
        try:
            with open(self.filename, "r") as file:
                data = json.load(file)
                self.expenses = [Expense.from_dict(item) for item in data]
        except FileNotFoundError:
            self.expenses = []
        except json.JSONDecodeError:
            self.expenses = []

    def save_to_file(self):
        with open(self.filename, "w") as file:
            json.dump([expense.to_dict() for expense in self.expenses], file, indent=4)

    # =============================
    # Core Features
    # =============================

    def add_expense(self):
        try:
            amount = float(input("Enter amount: "))
            category = input("Enter category: ").strip()
            description = input("Enter description: ").strip()

            expense = Expense(amount, category, description)
            self.expenses.append(expense)
            self.save_to_file()

            print("Expense added successfully!\n")

        except ValueError as e:
            print(f"Error: {e}\n")

    def view_expenses(self):
        if not self.expenses:
            print("No expenses recorded.\n")
            return

        print("\nAll Expenses")
        print("-" * 50)
        for i, expense in enumerate(self.expenses, start=1):
            print(f"{i}. {expense}")
        print("-" * 50 + "\n")

    def delete_expense(self):
        self.view_expenses()
        try:
            index = int(input("Enter expense number to delete: ")) - 1
            if 0 <= index < len(self.expenses):
                deleted = self.expenses.pop(index)
                self.save_to_file()
                print(f"Deleted: {deleted}\n")
            else:
                print("Invalid selection.\n")
        except ValueError:
            print("Please enter a valid number.\n")

    # =============================
    # Analytics
    # =============================

    def show_total(self):
        total = sum(expense.amount for expense in self.expenses)
        print(f"\nTotal Expenses: ${total:.2f}\n")

    def filter_by_category(self):
        category = input("Enter category to filter: ").strip().lower()
        filtered = [
            expense for expense in self.expenses
            if expense.category.lower() == category
        ]

        if not filtered:
            print("No matching expenses found.\n")
            return

        print(f"\nExpenses in '{category}':")
        for expense in filtered:
            print(expense)
        print()

    def monthly_summary(self):
        month = input("Enter month (YYYY-MM): ").strip()
        monthly = [
            expense for expense in self.expenses
            if expense.date.startswith(month)
        ]

        total = sum(expense.amount for expense in monthly)
        print(f"\nTotal for {month}: ${total:.2f}\n")

    def category_summary(self):
        summary = {}

        for expense in self.expenses:
            summary[expense.category] = summary.get(expense.category, 0) + expense.amount

        if not summary:
            print("No expenses recorded.\n")
            return

        print("\nCategory Breakdown:")
        for category, total in summary.items():
            print(f"{category}: ${total:.2f}")
        print()