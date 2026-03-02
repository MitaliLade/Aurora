import os


def send_message(text: str):
    bot_token = os.getenv("BOT_TOKEN")

    if not bot_token:
        print("[NOTIFIER] BOT_TOKEN not configured. Running in local mode.")
        print(f"[NOTIFIER] {text}")
        return

    # Future: actual Telegram API call will go here
    print(f"[NOTIFIER] Sending message using configured BOT_TOKEN")
    print(f"[NOTIFIER] {text}")