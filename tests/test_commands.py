import json
from unittest.mock import Mock

import pytest

from src.lambda_function import lambda_handler
from src.telegram_handler import handle_command


@pytest.mark.parametrize("command", ["/start", "/help", "/help@AWSOps_bot"])
def test_help(command):
    assert "/status" in handle_command(command, "1:2", None, None)


def test_webhook(monkeypatch):
    for key, value in {"TELEGRAM_WEBHOOK_SECRET": "test", "TELEGRAM_ALLOWED_USER_IDS": "2",
                       "TELEGRAM_ALLOWED_CHAT_IDS": "1", "PROJECT_TAG": "ChatOps",
                       "OWNER_TAG": "team", "CONFIRMATION_TABLE": ""}.items():
        monkeypatch.setenv(key, value)
    monkeypatch.setattr("src.lambda_function.boto3.client", Mock())
    message = {"from": {"id": 2}, "chat": {"id": 1}, "text": "/help"}
    event = {"headers": {}, "body": json.dumps({"message": message})}
    assert lambda_handler(event, None)["statusCode"] == 403
    event["headers"]["X-Telegram-Bot-Api-Secret-Token"] = "test"
    result = json.loads(lambda_handler(event, None)["body"])
    assert result["method"] == "sendMessage" and result["chat_id"] == 1
    message["from"]["id"] = 3
    event["body"] = json.dumps({"message": message})
    assert not lambda_handler(event, None)["body"]
