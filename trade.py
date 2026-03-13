from binance_client import get_client
from logger import get_logger

logger = get_logger()


def buy(symbol: str, quantity: float):
    """Place a BUY order"""

    if quantity <= 0:
        print("Quantity must be greater than 0")
        return

    client = get_client()

    try:
        client.create_test_order(
            symbol=symbol,
            side="BUY",
            type="MARKET",
            quantity=quantity
        )

        logger.info(f"BUY order placed: {symbol} {quantity}")
        print("BUY order executed successfully!")

    except Exception as e:
        logger.error(f"BUY order failed: {e}")
        print("Error placing BUY order.")


def sell(symbol: str, quantity: float):
    """Place a SELL order"""

    if quantity <= 0:
        print("Quantity must be greater than 0")
        return

    client = get_client()

    try:
        client.create_test_order(
            symbol=symbol,
            side="SELL",
            type="MARKET",
            quantity=quantity
        )

        logger.info(f"SELL order placed: {symbol} {quantity}")
        print("SELL order executed successfully!")

    except Exception as e:
        logger.error(f"SELL order failed: {e}")
        print("Error placing SELL order.")


def check_balance():
    """Display important account balances"""

    client = get_client()

    try:
        account = client.get_account()

        print("\nAccount Balances:\n")

        # Only show major assets
        important_assets = ["BTC", "ETH", "USDT", "BNB"]

        for asset in account["balances"]:
            asset_name = asset["asset"]
            free_balance = float(asset["free"])

            if asset_name in important_assets and free_balance > 0:
                print(f"{asset_name} : {free_balance}")

        logger.info("Fetched account balances")

    except Exception as e:
        logger.error(f"Balance fetch failed: {e}")
        print("Error fetching balance.")

def get_price(symbol: str):
    """Fetch current market price for a symbol"""

    client = get_client()

    try:
        ticker = client.get_symbol_ticker(symbol=symbol)

        price = ticker["price"]

        print(f"\nCurrent price of {symbol}: {price}\n")

        logger.info(f"Fetched price for {symbol}: {price}")

    except Exception as e:
        logger.error(f"Price fetch failed: {e}")
        print("Error fetching price.")