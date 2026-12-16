from unittest.mock import Mock

import pytest

from src.ec2_service import CommandError, EC2Service
from src.telegram_handler import handle_command

ID = "i-0123456789abcdef0"


def service(state="running"):
    client = Mock()
    vm = {"InstanceId": ID, "InstanceType": "t3.micro", "State": {"Name": state},
          "Tags": [{"Key": "Project", "Value": "ChatOps"}, {"Key": "Owner", "Value": "team"}]}
    pages = [{"Reservations": []}, {"Reservations": [{"Instances": [vm]}]}]
    client.get_paginator.return_value.paginate.return_value = pages
    return EC2Service(client, "ChatOps", "team"), vm


def test_list_and_status():
    ec2, vm = service()
    assert ID in handle_command("/list", "1:2", ec2, None)
    assert "running" in handle_command("/status " + ID, "1:2", ec2, None)
    vm["Tags"].pop()
    assert "Không có" in handle_command("/list", "1:2", ec2, None)


@pytest.mark.parametrize("action,state,new", [("start", "stopped", "pending"),
                                              ("stop", "running", "stopping")])
def test_confirmed_action(action, state, new):
    ec2, _ = service(state)
    store = Mock()
    store.issue.return_value = "024680"
    store.consume.return_value = (action, ID)
    method = getattr(ec2.client, action + "_instances")
    key = "StartingInstances" if action == "start" else "StoppingInstances"
    method.return_value = {key: [{"CurrentState": {"Name": new}}]}
    assert "024680" in handle_command(f"/{action} {ID}", "1:2", ec2, store)
    method.assert_not_called()
    assert new in handle_command("/confirm 024680", "1:2", ec2, store)
    method.assert_called_once_with(InstanceIds=[ID])


def test_recheck_tags_before_stop():
    ec2, vm = service()
    store = Mock()
    store.consume.return_value = ("stop", ID)
    handle_command("/stop " + ID, "1:2", ec2, store)
    vm["Tags"][1]["Value"] = "other"
    with pytest.raises(CommandError):
        handle_command("/confirm 123456", "1:2", ec2, store)
    ec2.client.stop_instances.assert_not_called()


@pytest.mark.parametrize("command", ["/status bad", "/stop " + ID, "/start " + ID])
def test_invalid_id_or_missing_table(command):
    ec2, _ = service()
    with pytest.raises(CommandError):
        handle_command(command, "1:2", ec2, None)
    ec2.client.start_instances.assert_not_called()
    ec2.client.stop_instances.assert_not_called()
