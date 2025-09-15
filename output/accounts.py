class Account:
    def __init__(self, initial_funds=0.0):
        self.balance = initial_funds
        self.initial_deposit = initial_funds
        self.portfolio = {}
        self.transactions = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError('Deposit amount must be positive.')
        self.balance += amount
        self.transactions.append(f'Deposited {amount}')

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError('Withdraw amount must be positive.')
        if amount > self.balance:
            raise ValueError('Insufficient funds.')
        self.balance -= amount
        self.transactions.append(f'Withdrawn {amount}')

    def buy_shares(self, symbol, quantity):
        price = get_share_price(symbol)
        cost = price * quantity
        if cost > self.balance:
            raise ValueError('Insufficient funds to buy shares.')
        self.balance -= cost
        if symbol in self.portfolio:
            self.portfolio[symbol] += quantity
        else:
            self.portfolio[symbol] = quantity
        self.transactions.append(f'Bought {quantity} shares of {symbol} at {price} each')

    def sell_shares(self, symbol, quantity):
        if symbol not in self.portfolio or self.portfolio[symbol] < quantity:
            raise ValueError('Insufficient shares to sell.')
        price = get_share_price(symbol)
        self.portfolio[symbol] -= quantity
        self.balance += price * quantity
        self.transactions.append(f'Sold {quantity} shares of {symbol} at {price} each')

    def total_portfolio_value(self):
        total_value = self.balance
        for symbol, quantity in self.portfolio.items():
            total_value += get_share_price(symbol) * quantity
        return total_value

    def profit_or_loss(self):
        return self.total_portfolio_value() - self.initial_deposit

    def report_holdings(self):
        return self.portfolio

    def report_transactions(self):
        return self.transactions


def get_share_price(symbol):
    prices = {'AAPL': 150.0, 'TSLA': 700.0, 'GOOGL': 2800.0}
    return prices.get(symbol, 0.0)


# Example usage
if __name__ == '__main__':
    account = Account(1000.0)
    account.deposit(500)
    account.buy_shares('AAPL', 2)
    account.sell_shares('AAPL', 1)
    account.withdraw(300)
    print('Holdings:', account.report_holdings())
    print('Transactions:', account.report_transactions())
    print('Total Portfolio Value:', account.total_portfolio_value())
    print('Profit or Loss:', account.profit_or_loss())