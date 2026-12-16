"""Kiểm tra nguồn webhook và danh sách người dùng được phép."""
import hmac
import os


def valid_webhook(headers):
    expected = os.getenv("TELEGRAM_WEBHOOK_SECRET", "")
    supplied = next((v for k, v in headers.items()
                     if k.lower() == "x-telegram-bot-api-secret-token"), "")
    return bool(expected) and hmac.compare_digest(expected.encode(), supplied.encode())


def allowed(user_id, chat_id):
    def ids(key):
        return {v.strip() for v in os.getenv(key, "").split(",") if v.strip()}

    return (str(user_id) in ids("TELEGRAM_ALLOWED_USER_IDS")
            and str(chat_id) in ids("TELEGRAM_ALLOWED_CHAT_IDS"))
