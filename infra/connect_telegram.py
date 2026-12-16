"""Kết nối bot ChatOps từ Terminal. Không lưu token hay secret vào tệp."""
import getpass
import json
import re
import secrets
import sys
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, Request, build_opener

ENDPOINT = "https://oewmlk102e.execute-api.us-east-1.amazonaws.com/telegram"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def post(url, data, headers=None):
    request = Request(url, json.dumps(data).encode(), headers or {})
    request.add_header("Content-Type", "application/json")
    with build_opener(NoRedirect).open(request, timeout=15) as response:
        raw = response.read()
    return json.loads(raw) if raw else {}


def read_hidden(label):
    if sys.platform == "win32":
        try:
            import tkinter as tk
            from tkinter import simpledialog
        except ImportError:
            pass
        else:
            try:
                root = tk.Tk()
                root.withdraw()
                try:
                    value = simpledialog.askstring("ChatOps", label, show="*", parent=root)
                finally:
                    root.destroy()
                if value is None:
                    sys.exit("Đã hủy.")
                return value
            except tk.TclError:
                pass
    return getpass.getpass(label + " (ẩn, dán bằng Ctrl+Shift+V): ")


def read_token():
    for _ in range(3):
        token = read_hidden("Dán Bot Token từ BotFather").strip(" \t\r\n\u200b\ufeff\u200e\u200f")
        if re.fullmatch(r"[0-9]+:[A-Za-z0-9_-]+", token):
            return token
        if not token or "\x16" in token:
            print("Chưa nhận được nội dung dán. Hãy sao chép lại token.")
        elif "\\" in token:
            print("Có dấu gạch chéo ngược thừa. Chỉ dán token.")
        else:
            print("Chỉ sao chép token gồm số, dấu hai chấm và chuỗi phía sau.")
    sys.exit("Chưa nhận được token đúng định dạng. Chưa kết nối Telegram.")


def main():
    if not sys.stdin.isatty():
        sys.exit("Hãy chạy trong Terminal tương tác của VS Code.")
    token = read_token()

    def telegram(method, **params):
        result = post(f"https://api.telegram.org/bot{token}/{method}", params)
        if not result.get("ok"):
            sys.exit(f"Telegram từ chối {method}.")
        return result["result"]

    if telegram("getMe").get("username", "").lower() != "awsops_bot":
        sys.exit("Token không thuộc @AWSOps_bot.")
    current = telegram("getWebhookInfo")["url"]
    if current and current != ENDPOINT:
        sys.exit("Bot đang có webhook khác. Chưa thay đổi webhook.")
    if current:
        print("Webhook đã trỏ đúng API. Dùng ID thật đã cấu hình trong Lambda.")
        user = int(input("User ID: "))
        chat = int(input("Chat ID riêng: "))
    else:
        marker = "/start " + secrets.token_hex(5)
        print("Gửi riêng cho @AWSOps_bot trên Telegram:", marker)
        input("Gửi xong nhấn Enter tại đây...")
        updates = telegram("getUpdates", allowed_updates=["message"], timeout=5)
        for update in reversed(updates):
            msg = update.get("message", {})
            if msg.get("text") == marker and msg["chat"]["type"] == "private":
                user, chat = msg["from"]["id"], msg["chat"]["id"]
                break
        else:
            sys.exit("Chưa thấy tin nhắn khớp. Chạy lại và gửi đúng mã mới.")
    if user <= 0 or user != chat:
        sys.exit("Cần dùng cuộc trò chuyện riêng với bot.")
    print("Cập nhật Lambda → Configuration → Environment variables → Edit")
    print("TELEGRAM_ALLOWED_USER_IDS =", user)
    print("TELEGRAM_ALLOWED_CHAT_IDS =", chat)
    input("Sau khi Save và Lambda cập nhật thành công, nhấn Enter...")
    secret = read_hidden("TELEGRAM_WEBHOOK_SECRET giống trong Lambda").strip()
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,256}", secret):
        sys.exit("Webhook secret sai định dạng.")
    event = {"message": {"from": {"id": user}, "chat": {"id": chat}, "text": "/help"}}
    result = post(ENDPOINT, event, {"X-Telegram-Bot-Api-Secret-Token": secret})
    if result.get("method") != "sendMessage" or result.get("chat_id") != chat or "/list" not in result.get("text", ""):
        sys.exit("API chưa trả đúng /help. Kiểm tra ID, handler và biến môi trường.")
    print("API trả đúng /help. Đích webhook:", ENDPOINT)
    if input("Nhập OK để đăng ký webhook cho @AWSOps_bot: ").strip() != "OK":
        sys.exit("Chưa đăng ký webhook.")
    telegram("setWebhook", url=ENDPOINT, secret_token=secret, allowed_updates=["message"])
    info = telegram("getWebhookInfo")
    if info["url"] != ENDPOINT:
        sys.exit("Chưa xác minh được URL webhook.")
    print("Đã xác minh URL webhook. Gửi /help và /list trong Telegram.")
    print("Số bản tin đang chờ:", info["pending_update_count"])


if __name__ == "__main__":
    try:
        main()
    except HTTPError as error:
        sys.exit(f"HTTP {error.code}. Kiểm tra token, webhook secret, route và quyền gọi Lambda.")
    except (OSError, ValueError, KeyError, AttributeError, TypeError):
        sys.exit("Kiểm tra kết nối, ID và phản hồi API. Không gửi token hoặc secret.")
