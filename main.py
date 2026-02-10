from datetime import datetime, timezone

from api import get_account_balance, get_message_logs


def print_report():
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    print("=== Plivo Account Health Report ===")
    print(f"Timestamp: {timestamp}")
    print()

    # Balance section
    balance_data = get_account_balance()
    print("[Balance]")
    if "error" in balance_data:
        print(f"  Error: {balance_data['error']}")
    else:
        print(f"  Current Balance: ${balance_data['balance']}")
    print()

    # Messages section
    msg_data = get_message_logs()
    print("[Messages Today]")
    if "error" in msg_data:
        print(f"  Error: {msg_data['error']}")
        return

    messages = msg_data["messages"]
    total = len(messages)
    delivered = sum(1 for m in messages if m["status"] == "delivered")
    failed = [m for m in messages if m["status"] in ("failed", "undelivered")]

    print(f"  Total Sent: {total}")
    print(f"  Delivered: {delivered}")
    print(f"  Failed: {len(failed)}")

    if failed:
        print()
        print("[Failed Message Details]")
        for m in failed:
            error = m["error_code"] or "N/A"
            print(f"  - To: {m['to']}, Error: {error}, Time: {m['time']}")


if __name__ == "__main__":
    print_report()
