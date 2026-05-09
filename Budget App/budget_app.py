class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description = ''):
        self.ledger.append({'amount': amount, 'description': description})

    def withdraw(self, amount, description = ''):
        if self.get_balance() >= amount:
            self.ledger.append({'amount': -amount, 'description': description})
            return True
        else:
            return False
        
    def get_balance(self):
        return sum(item['amount'] for item in self.ledger)
    
    def transfer(self, amount, other):
        if self.get_balance() >= amount:
            self.ledger.append({'amount': -amount, 'description': 'Transfer to ' + other.name})
            other.ledger.append({'amount': amount, 'description': 'Transfer from ' + self.name})
            return True
        else:
            return False
        
    def check_funds(self, amount):
        if amount > self.get_balance():
            return False
        else:
            return True

    def __str__(self):
        # Title
        title = self.name.center(30, '*') + "\n"

        # Ledger entries
        items = ""
        for entry in self.ledger:
            desc = entry["description"][:23]
            amount = entry["amount"]
            items += desc.ljust(23) + f"{amount:.2f}".rjust(7) + "\n"

        # Total
        total = f"Total: {self.get_balance():.2f}"

        return title + items + total

     

def create_spend_chart(categories):
    def get_withdrawals(category):
        total = 0
        for item in category.ledger:
            if item["amount"] < 0:
                total += -item["amount"]
        return total

    total_spent = sum(get_withdrawals(cat) for cat in categories)

    percentages = []
    for cat in categories:
        spent = get_withdrawals(cat)
        percent = int((spent / total_spent) * 100)
        percent = percent // 10 * 10
        percentages.append(percent)

    chart = "Percentage spent by category\n"

    for i in range(100, -1, -10):
        line = str(i).rjust(3) + "|"
        for p in percentages:
            if p >= i:
                line += " o "
            else:
                line += "   "
        chart += line + " \n"

    chart += "    " + "-" * (len(categories) * 3 + 1) + "\n"

    names = [cat.name for cat in categories]
    max_len = max(len(name) for name in names)

    for i in range(max_len):
        line = "     "
        for name in names:
            if i < len(name):
                line += name[i] + "  "
            else:
                line += "   "
        chart += line + "\n"

    return chart
food = Category('Food')
food.deposit(1000, 'initial deposit')
food.withdraw(10.15, 'groceries')
food.withdraw(15.89, 'restaurant and more food for dessert')
clothing = Category('Clothing')
food.transfer(50, clothing)
print(food)
print(create_spend_chart([food, clothing]))