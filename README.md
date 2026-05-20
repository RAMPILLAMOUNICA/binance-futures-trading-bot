# Binance Futures Testnet Trading Bot

A simple Python CLI trading bot for Binance Futures Testnet.

## Features

- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- CLI input validation
- Logging for requests/responses/errors
- Structured modular code

---

## Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
├── .env
├── cli.py
├── requirements.txt
└── README.md
```

---

## Setup Instructions

### 1. Clone Repository

```bash
git clone <your_repo_url>
cd trading_bot
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

Windows:

```bash
venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Create .env File

```env
API_KEY=your_api_key
API_SECRET=your_secret_key
```

---

## Usage Examples

### MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 95000
```

---

## Logging

Logs are stored inside:

```text
logs/bot.log
```

---

## Assumptions

- Binance Futures Testnet account is configured
- API keys are valid
- User has sufficient testnet balance