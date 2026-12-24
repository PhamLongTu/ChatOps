import json
import os
import urllib.request

import boto3

secrets = boto3.client("secretsmanager")


def get_bot_token():
    result = secrets.get_secret_value(
        SecretId=os.environ["TELEGRAM_TOKEN_SECRET_ARN"]
    )
    value = result["SecretString"]

    # Secret có thể là token thuần hoặc JSON:
    # {"telegram_bot_token": "TOKEN"}
    try:
        data = json.loads(value)
    except json.JSONDecodeError:
        return value.strip()

    if isinstance(data, dict):
        return data["telegram_bot_token"]

    raise ValueError("Secret Telegram không đúng định dạng")


def get_instance_id(alarm):
    dimensions = alarm.get("Trigger", {}).get("Dimensions", [])
    for dimension in dimensions:
        if dimension.get("name") == "InstanceId":
            return dimension.get("value")
    return None


def send_telegram(text):
    token = get_bot_token()
    chat_id = os.environ["TELEGRAM_CHAT_ID"]

    body = json.dumps({
        "chat_id": chat_id,
        "text": text,
    }).encode("utf-8")

    request = urllib.request.Request(
        f"https://api.telegram.org/bot{token}/sendMessage",
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    # Không in URL hoặc token ra log.
    with urllib.request.urlopen(request, timeout=10) as response:
        result = json.loads(response.read().decode("utf-8"))

    if not result.get("ok"):
        raise RuntimeError("Telegram không nhận tin nhắn")


def lambda_handler(event, context):
    expected_topic = os.environ["SNS_TOPIC_ARN"]
    sent = 0

    for record in event.get("Records", []):
        sns = record.get("Sns", {})

        # Chỉ xử lý tin từ SNS topic đã cấu hình.
        if sns.get("TopicArn") != expected_topic:
            continue

        try:
            alarm = json.loads(sns["Message"])
        except (KeyError, json.JSONDecodeError) as error:
            raise ValueError("SNS message không phải JSON alarm hợp lệ") from error

        name = alarm.get("AlarmName", "CloudWatch Alarm")
        state = alarm.get("NewStateValue", "UNKNOWN")
        reason = alarm.get("NewStateReason", "Không có lý do")
        changed_at = alarm.get("StateChangeTime", "Không có thời gian")
        region = alarm.get("Region", "Không rõ region")
        instance_id = get_instance_id(alarm)

        lines = [
            f"EC2 Alarm: {name}",
            f"Trạng thái: {state}",
            f"Thời điểm: {changed_at}",
            f"Region: {region}",
        ]

        if instance_id:
            lines.append(f"Instance: {instance_id}")

        lines.append(f"Lý do: {reason}")
        send_telegram("\n".join(lines))
        sent += 1

    return {"sent": sent}