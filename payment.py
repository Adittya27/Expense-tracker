class ExpenseTracker:

    def __init__(self):
        self.transactions = []

    def add_income(self, category, amount, date, description):

        transaction = {
            "type": "Income",
            "category": category,
            "amount": amount,
            "date": date,
            "description": description
        }

        self.transactions.append(transaction)

    def add_expense(self, category, amount, date, description):

        transaction = {
            "type": "Expense",
            "category": category,
            "amount": amount,
            "date": date,
            "description": description
        }

        self.transactions.append(transaction)

    def view_transactions(self):

        return self.transactions

    def total_income(self):

        total = 0

        for transaction in self.transactions:

            if transaction["type"] == "Income":
                total += transaction["amount"]

        return total

    def total_expense(self):

        total = 0

        for transaction in self.transactions:

            if transaction["type"] == "Expense":
                total += transaction["amount"]

        return total

    def balance(self):

        return self.total_income() - self.total_expense()

    def category_summary(self):

        summary = {}

        for transaction in self.transactions:

            if transaction["type"] == "Expense":

                category = transaction["category"]

                if category in summary:
                    summary[category] += transaction["amount"]

                else:
                    summary[category] = transaction["amount"]

        return summary