from datetime import datetime


class Expense:
    def __init__(self, amount, category, description, date=None):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        self.amount = amount
        self.category = category
        self.description = description
        self.date = date if date else datetime.now().strftime("%Y-%m-%d")

    def to_dict(self):
        return {
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date
        }

    @staticmethod
    def from_dict(data):
        return Expense(
            data["amount"],
            data["category"],
            data["description"],
            data["date"]
        )

    def __str__(self):
        return f"${self.amount:.2f} | {self.category} | {self.description} | {self.date}"