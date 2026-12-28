class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({"amount": amount, "description": description})

    def withdraw(self, amount, description=""):
        if not self.check_funds(amount):
            return False
        self.ledger.append({"amount": -amount, "description": description})
        return True

    def get_balance(self):
        return sum(entry["amount"] for entry in self.ledger)

    def check_funds(self, amount):
        return amount <= self.get_balance()

    def transfer(self, amount, destination):
        if not self.check_funds(amount):
            return False
        self.withdraw(amount, f"Transfer to {destination.name}")
        destination.deposit(amount, f"Transfer from {self.name}")
        return True

    def __len__(self):
        return len(self.ledger)

    def __getitem__(self, index):
        if isinstance(index, slice):
            return list(self.ledger[index])
        return self.ledger[index]

    def __iter__(self):
        return iter(self.ledger)

    def __str__(self):
        title = f"{self.name[:30]:*^30}"
        lines = [title]

        for entry in self.ledger:
            description = entry["description"][:23]
            amount_str = f"{entry['amount']:.2f}"
            if len(amount_str) > 7:
                amount_str = amount_str[:7]
            lines.append(f"{description:<23}{amount_str:>7}")

        total_line = f"Total: {self.get_balance():.2f}"
        lines.append(f"{total_line:<30}")
        return "\n".join(lines)


def create_spend_summary(categories):
    if not categories:
        return {}

    spending = []
    for category in categories:
        cat_spent = sum(
            -entry["amount"] for entry in category.ledger if entry["amount"] < 0
        )
        spending.append(cat_spent)

    total_spent = sum(spending)
    summary = {}

    for category, cat_spent in zip(categories, spending):
        if total_spent == 0:
            summary[category.name] = 0.0
        else:
            summary[category.name] = round((cat_spent / total_spent) * 100, 2)

    return summary
