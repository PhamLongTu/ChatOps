from unittest.mock import Mock

import pytest
from botocore.exceptions import ClientError

from src.confirmation import Confirmations
from src.ec2_service import CommandError
from src.telegram_handler import handle_command


def test_rejected_confirmation_never_changes_ec2():
    table, ec2 = Mock(), Mock()
    table.delete_item.side_effect = ClientError(
        {"Error": {"Code": "ConditionalCheckFailedException"}}, "DeleteItem"
    )
    with pytest.raises(CommandError):
        handle_command("/confirm 123456", "1:2", ec2, Confirmations(table))
    ec2.change.assert_not_called()


def test_cancel():
    table = Mock()
    table.delete_item.return_value = {"Attributes": {"actor": "1:2"}}
    assert "Đã hủy" in handle_command("/cancel", "1:2", None, Confirmations(table))
    table.delete_item.assert_called_once_with(Key={"actor": "1:2"}, ReturnValues="ALL_OLD")
