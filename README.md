# Prime Trading CLI

**Prime Trading CLI** is a Python-based command-line trading automation tool that interacts with the **Binance Testnet API**.
It enables users to place simulated trades, check account balances, and fetch real-time market prices directly from the terminal.

This project demonstrates core concepts used in **algorithmic trading systems**, including API integration, command-line interfaces, structured logging, and robust error handling.

---

## Features

* **Place BUY orders** using Binance Testnet
* **Place SELL orders** for supported trading pairs
* **Fetch account balances** with clean output
* **Retrieve live market prices** for any trading symbol
* **Structured logging** for trade and system events
* **Error handling and validation** for reliable execution
* **Command-line interface (CLI)** built with Typer

---

## Tech Stack

* **Python** – Core programming language
* **Binance Testnet API** – Simulated crypto trading environment
* **Typer** – Modern CLI framework for Python
* **Loguru** – Structured logging library
* **Requests** – HTTP request handling

---

## Project Structure

```
prime-trading-cli
│
├── main.py              # CLI entry point
├── trade.py             # Trading logic (buy, sell, balance, price)
├── binance_client.py    # Binance API client configuration
├── config.py            # API configuration
├── logger.py            # Logging setup
├── requirements.txt     # Project dependencies
├── trades.log           # Generated log file
└── README.md
```

---

## Installation

1. Clone the repository:

```
git clone <repository-url>
cd prime-trading-cli
```

2. Install dependencies:

```
pip install -r requirements.txt
```

---

## Configuration

Before running the application, generate **Binance Testnet API keys**:

https://testnet.binance.vision/

Then update `config.py`:

```
API_KEY = "YOUR_API_KEY"
API_SECRET = "YOUR_SECRET_KEY"
BASE_URL = "https://testnet.binance.vision"
```

---

## Usage

### Check Account Balance

```
python main.py balance
```

### Get Current Market Price

```
python main.py price BTCUSDT
```

### Place a BUY Order

```
python main.py buy-order BTCUSDT 0.01
```

### Place a SELL Order

```
python main.py sell-order BTCUSDT 0.01
```

---

## Example Output

```
Account Balances:

BNB : 1.0
BTC : 1.0
USDT : 10000.0
ETH : 1.0
```

```
Current price of BTCUSDT: 71326.67
```

```
BUY order executed successfully!
SELL order executed successfully!
```

---

## Logging

All trading operations and system events are recorded in:

```
trades.log
```

Example log entry:

```
INFO | BUY order placed: BTCUSDT 0.01
INFO | Fetched account balances
INFO | Fetched price for BTCUSDT
```

---

## Security Note

API keys should **never be committed to version control**.
Replace them in `config.py` with your own Binance Testnet credentials before running the application.

---

## Future Improvements

Potential enhancements include:

* Trade history tracking
* Order status monitoring
* Real-time market data streaming
* Docker containerization
* Integration with algorithmic trading strategies

---

## License

This project is intended for **educational and demonstration purposes** using the Binance Testnet environment.
