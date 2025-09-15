import unittest
from accounts import Account, get_share_price

class TestAccount(unittest.TestCase):
    def setUp(self):
        self.account = Account(1000.0)

    def test_initial_balance(self):
        self.assertEqual(self.account.balance, 1000.0)

    def test_deposit(self):
        self.account.deposit(500)
        self.assertEqual(self.account.balance, 1500.0)
        with self.assertRaises(ValueError):
            self.account.deposit(-100)

    def test_withdraw(self):
        self.account.withdraw(300)
        self.assertEqual(self.account.balance, 700.0)
        with self.assertRaises(ValueError):
            self.account.withdraw(1000)
        with self.assertRaises(ValueError):
            self.account.withdraw(-100)

    def test_buy_shares(self):
        self.account.buy_shares('AAPL', 2)
        self.assertEqual(self.account.portfolio['AAPL'], 2)
        with self.assertRaises(ValueError):
            self.account.buy_shares('AAPL', 10)

    def test_sell_shares(self):
        self.account.buy_shares('AAPL', 2)
        self.account.sell_shares('AAPL', 1)
        self.assertEqual(self.account.portfolio['AAPL'], 1)
        with self.assertRaises(ValueError):
            self.account.sell_shares('AAPL', 5)

    def test_total_portfolio_value(self):
        self.account.buy_shares('TSLA', 1)
        self.assertEqual(self.account.total_portfolio_value(), 1000.0 + get_share_price('TSLA'))

    def test_profit_or_loss(self):
        self.account.withdraw(200)
        self.account.buy_shares('AAPL', 1)
        self.assertTrue(self.account.profit_or_loss() < 0)

    def test_report_holdings(self):
        self.account.buy_shares('AAPL', 1)
        self.assertEqual(self.account.report_holdings(), {'AAPL': 1})

    def test_report_transactions(self):
        self.account.deposit(500)
        transactions = self.account.report_transactions()
        self.assertIn('Deposited 500', transactions)

if __name__ == '__main__':
    unittest.main()