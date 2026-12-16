"""Lưu một yêu cầu cho mỗi cặp chat và người dùng trên DynamoDB."""
import secrets
import time

from botocore.exceptions import ClientError

from .ec2_service import CommandError


class Confirmations:
    def __init__(self, table):
        self.table = table

    def issue(self, actor, action, instance_id):
        code = f"{secrets.randbelow(1_000_000):06d}"
        self.table.put_item(Item={
            "actor": actor, "code": code, "action": action,
            "instance_id": instance_id, "expires_at": int(time.time()) + 60,
        })
        return code

    def consume(self, actor, code):
        try:
            result = self.table.delete_item(
                Key={"actor": actor}, ReturnValues="ALL_OLD",
                ConditionExpression="#code = :code AND expires_at > :now",
                ExpressionAttributeNames={"#code": "code"},
                ExpressionAttributeValues={":code": code, ":now": int(time.time())},
            )
        except ClientError as error:
            if error.response["Error"]["Code"] != "ConditionalCheckFailedException":
                raise
            raise CommandError("Mã sai, hết hạn hoặc đã được sử dụng.") from error
        item = result["Attributes"]
        return item["action"], item["instance_id"]

    def cancel(self, actor):
        return "Attributes" in self.table.delete_item(
            Key={"actor": actor}, ReturnValues="ALL_OLD"
        )
