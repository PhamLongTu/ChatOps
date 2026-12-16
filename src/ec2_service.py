"""Truy vấn EC2 theo hai tag và kiểm tra lại trước khi đổi trạng thái."""
import re


class CommandError(Exception):
    """Lỗi có thể hiển thị cho người dùng Telegram."""


class EC2Service:
    def __init__(self, client, project, owner):
        if not project or not owner:
            raise ValueError("Thiếu cấu hình tag")
        self.client = client
        self.tags = {"Project": project, "Owner": owner}

    def instances(self, instance_id=None):
        filters = [{"Name": f"tag:{k}", "Values": [v]} for k, v in self.tags.items()]
        if instance_id is not None:
            if not re.fullmatch(r"i-[0-9a-f]{8}(?:[0-9a-f]{9})?", instance_id):
                raise CommandError("Instance ID sai định dạng. Dùng /list để xem ID.")
            filters.append({"Name": "instance-id", "Values": [instance_id]})
        pages = self.client.get_paginator("describe_instances").paginate(Filters=filters)
        for page in pages:
            for reservation in page["Reservations"]:
                for vm in reservation["Instances"]:
                    tags = {t["Key"]: t.get("Value", "") for t in vm.get("Tags", [])}
                    if any(tags.get(k) != v for k, v in self.tags.items()):
                        continue
                    if instance_id is not None and vm["InstanceId"] != instance_id:
                        continue
                    yield vm

    def get(self, instance_id):
        vm = next(self.instances(instance_id), None)
        if vm is None:
            raise CommandError("Không tìm thấy EC2 thuộc dự án với ID này.")
        return vm

    def check(self, action, instance_id):
        required = {"start": "stopped", "stop": "running"}[action]
        state = self.get(instance_id)["State"]["Name"]
        if state != required:
            raise CommandError(f"{instance_id} đang ở trạng thái {state}. Không gửi lệnh.")

    def change(self, action, instance_id):
        self.check(action, instance_id)
        if action == "start":
            result = self.client.start_instances(InstanceIds=[instance_id])["StartingInstances"]
        else:
            result = self.client.stop_instances(InstanceIds=[instance_id])["StoppingInstances"]
        return result[0]["CurrentState"]["Name"]
