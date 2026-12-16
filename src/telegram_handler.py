"""Phân tích lệnh Telegram và tạo phản hồi dạng văn bản."""
import re

from .ec2_service import CommandError

HELP = """ChatOps • Quản lý EC2
/list — Xem danh sách máy
/status <id> — Xem trạng thái
/start <id> — Yêu cầu bật máy
/stop <id> — Yêu cầu dừng máy
/confirm <mã> — Xác nhận trong 60 giây
/cancel — Hủy yêu cầu
/help — Xem hướng dẫn"""


def describe(vm):
    name = next((t["Value"] for t in vm.get("Tags", []) if t["Key"] == "Name"), "EC2")
    return f"{name} | {vm['InstanceType']} | {vm['State']['Name']}\n{vm['InstanceId']}"


def handle_command(text, actor, ec2, confirmations):
    parts = text.strip().split()
    if not parts:
        return HELP
    command, _, bot = parts[0].lower().partition("@")
    if bot and bot != "awsops_bot":
        return None
    args = parts[1:]
    if command in ("/start", "/help") and not args:
        return HELP
    if command == "/list" and not args:
        rows = [describe(vm) for vm in ec2.instances()]
        if not rows:
            return "Không có EC2 thuộc dự án."
        reply = f"Tổng số EC2: {len(rows)}"
        for row in rows:
            if len(reply) + len(row) > 3900:
                return reply + "\nDanh sách đã được rút gọn."
            reply += "\n\n" + row
        return reply
    if command == "/status" and len(args) == 1:
        return describe(ec2.get(args[0]))
    if command in ("/start", "/stop", "/confirm", "/cancel"):
        if len(args) != (0 if command == "/cancel" else 1):
            return HELP
        if confirmations is None:
            raise CommandError("Chưa cấu hình lưu xác nhận. Chỉ có thể xem EC2.")
        if command == "/cancel":
            return "Đã hủy yêu cầu." if confirmations.cancel(actor) else "Không có yêu cầu."
        if command == "/confirm":
            if not re.fullmatch(r"[0-9]{6}", args[0]):
                raise CommandError("Nhập /confirm kèm mã 6 chữ số.")
            action, instance_id = confirmations.consume(actor, args[0])
            state = ec2.change(action, instance_id)
            return f"Đã gửi lệnh {action} cho {instance_id}. Trạng thái: {state}."
        action = command[1:]
        ec2.check(action, args[0])
        code = confirmations.issue(actor, action, args[0])
        return (f"Xác nhận {action} {args[0]} trong 60 giây bằng /confirm {code}.\n"
                "Dùng /cancel để hủy.")
    return "Sai cú pháp hoặc lệnh chưa hỗ trợ. Xem /help."
