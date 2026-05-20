from bot.client import client

try:
    balance = client.futures_account_balance()
    print("CONNECTED SUCCESSFULLY!")
    print(balance)

except Exception as e:
    print("ERROR:", str(e))