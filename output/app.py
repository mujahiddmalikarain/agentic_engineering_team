import gradio as gr
from accounts import Account, get_share_price

account = Account()

def create_account(initial_funds):
    global account
    account = Account(initial_funds)
    return f"Account created with initial funds: {initial_funds}"

def deposit_funds(amount):
    account.deposit(amount)
    return f"Deposited: {amount}"

def withdraw_funds(amount):
    try:
        account.withdraw(amount)
        return f"Withdrawn: {amount}"
    except ValueError as e:
        return str(e)

def buy_shares(symbol, quantity):
    try:
        account.buy_shares(symbol, quantity)
        return f"Bought {quantity} shares of {symbol}"
    except ValueError as e:
        return str(e)

def sell_shares(symbol, quantity):
    try:
        account.sell_shares(symbol, quantity)
        return f"Sold {quantity} shares of {symbol}"
    except ValueError as e:
        return str(e)

def report_holdings():
    return account.report_holdings()

def report_transactions():
    return account.report_transactions()

def total_portfolio_value():
    return account.total_portfolio_value()

def profit_or_loss():
    return account.profit_or_loss()

interface = gr.Interface(
    fn=create_account,
    inputs="number",
    outputs="text",
    title="Trading Account Management",
    description="Create an account with initial funds"
)

deposit_interface = gr.Interface(
    fn=deposit_funds,
    inputs="number",
    outputs="text",
    title="Deposit Funds",
    description="Deposit funds into your account"
)

withdraw_interface = gr.Interface(
    fn=withdraw_funds,
    inputs="number",
    outputs="text",
    title="Withdraw Funds",
    description="Withdraw funds from your account"
)

buy_interface = gr.Interface(
    fn=buy_shares,
    inputs=["text", "number"],
    outputs="text",
    title="Buy Shares",
    description="Buy shares of a selected company"
)

sell_interface = gr.Interface(
    fn=sell_shares,
    inputs=["text", "number"],
    outputs="text",
    title="Sell Shares",
    description="Sell shares of a selected company"
)

holdings_interface = gr.Interface(
    fn=report_holdings,
    inputs=None,
    outputs="json",
    title="Report Holdings",
    description="View your current holdings"
)

transactions_interface = gr.Interface(
    fn=report_transactions,
    inputs=None,
    outputs="json",
    title="Report Transactions",
    description="View your transaction history"
)

value_interface = gr.Interface(
    fn=total_portfolio_value,
    inputs=None,
    outputs="number",
    title="Total Portfolio Value",
    description="Calculate the total value of your portfolio"
)

profit_loss_interface = gr.Interface(
    fn=profit_or_loss,
    inputs=None,
    outputs="number",
    title="Profit or Loss",
    description="Calculate your profit or loss"
)

app = gr.TabbedInterface(
    [interface, deposit_interface, withdraw_interface, buy_interface, sell_interface, holdings_interface, transactions_interface, value_interface, profit_loss_interface],
    ["Create Account", "Deposit", "Withdraw", "Buy Shares", "Sell Shares", "Holdings", "Transactions", "Total Value", "Profit/Loss"]
)

app.launch()