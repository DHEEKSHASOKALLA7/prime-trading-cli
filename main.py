import typer
from trade import buy, sell, check_balance, get_price

app = typer.Typer()

@app.command()
def buy_order(symbol: str, quantity: float):
    buy(symbol, quantity)

@app.command()
def sell_order(symbol: str, quantity: float):
    sell(symbol, quantity)

@app.command()
def balance():
    check_balance()

@app.command()
def price(symbol: str):
    get_price(symbol)

if __name__ == "__main__":
    app()