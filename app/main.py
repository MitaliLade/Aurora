import random
from app.quotes import quotes
from app.notifier import send_message


def get_daily_quote():
    return random.choice(quotes)


def lambda_handler(event=None, context=None):
    quote = get_daily_quote()
    send_message(quote)
    return {"status": "success", "quote": quote}


if __name__ == "__main__":
    lambda_handler()