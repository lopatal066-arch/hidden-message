"""Minimal Telegram bot: replies to /start with a fixed quote."""
import os
import time
import requests

TOKEN = os.environ["BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}"
REPLY = "If the king doesn't lead, how can he expect the subordinates to follow?"


def handle(update: dict) -> None:
    message = update.get("message") or update.get("edited_message")
    if not message:
        return
    text = (message.get("text") or "").strip()
    chat_id = message["chat"]["id"]
    if text == "/start" or text.startswith("/start@"):
        requests.post(
            f"{API}/sendMessage",
            json={"chat_id": chat_id, "text": REPLY},
            timeout=30,
        ).raise_for_status()


def main() -> None:
    offset = None
    while True:
        try:
            params = {"timeout": 25}
            if offset is not None:
                params["offset"] = offset
            r = requests.get(f"{API}/getUpdates", params=params, timeout=40)
            r.raise_for_status()
            for update in r.json().get("result", []):
                offset = update["update_id"] + 1
                handle(update)
        except Exception as exc:  # keep polling on transient network errors
            print("error:", exc, flush=True)
            time.sleep(3)


if __name__ == "__main__":
    main()
