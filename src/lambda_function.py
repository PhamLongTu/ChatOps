"""Điểm vào API Gateway HTTP API cho webhook Telegram."""
import base64
import json
import logging
import os

import boto3
from botocore.exceptions import BotoCoreError, ClientError

from .authorization import allowed, valid_webhook
from .confirmation import Confirmations
from .ec2_service import CommandError, EC2Service
from .telegram_handler import handle_command


def lambda_handler(event, context):
    if not valid_webhook(event.get("headers") or {}):
        return {"statusCode": 403, "body": "Forbidden"}
    try:
        body = event["body"]
        if event.get("isBase64Encoded"):
            body = base64.b64decode(body, validate=True)
        update = json.loads(body)
        message = update.get("message") or {}
        text = message.get("text")
        if not isinstance(text, str):
            return {"statusCode": 200, "body": ""}
        user_id, chat_id = message["from"]["id"], message["chat"]["id"]
    except (ValueError, TypeError, KeyError, AttributeError):
        return {"statusCode": 400, "body": "Invalid update"}

    if not allowed(user_id, chat_id):
        return {"statusCode": 200, "body": ""}
    try:
        region = os.getenv("AWS_REGION", "us-east-1")
        ec2 = EC2Service(boto3.client("ec2", region_name=region),
                         os.environ["PROJECT_TAG"], os.environ["OWNER_TAG"])
        table = os.getenv("CONFIRMATION_TABLE")
        confirmations = None
        if table:
            db = boto3.resource("dynamodb", region_name=region)
            confirmations = Confirmations(db.Table(table))
        reply = handle_command(text, f"{chat_id}:{user_id}", ec2, confirmations)
    except CommandError as error:
        reply = str(error)
    except (BotoCoreError, ClientError, KeyError, ValueError) as error:
        logging.error("AWS command failed: %s", type(error).__name__)
        reply = "Không thực hiện được lệnh. Kiểm tra cấu hình và quyền AWS."

    # Telegram nhận sendMessage trực tiếp trong phản hồi HTTPS của webhook.
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({"method": "sendMessage", "chat_id": chat_id,
                            "text": reply}, ensure_ascii=False) if reply else "",
    }
