import random
from app.quotes import quotes

def get_daily_quote():
    return random.choice(quotes)

if __name__ == "__main__":
    print(get_daily_quote())