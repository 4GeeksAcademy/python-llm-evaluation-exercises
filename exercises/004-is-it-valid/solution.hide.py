import json

CATEGORIES = ["FLIGHT", "HOTEL", "REFUND"]


def failed_checks(answer):
    try:
        data = json.loads(answer)
    except json.JSONDecodeError:
        return ["json"]
    if not isinstance(data, dict):
        return ["json"]
    failed = []
    summary = data.get("summary", "")
    if data.get("category") not in CATEGORIES:
        failed.append("category")
    if not 1 <= len(summary) <= 60:
        failed.append("length")
    if "@" in summary:
        failed.append("privacy")
    return failed


print(failed_checks('{"category": "HOTEL", "summary": "Wants a room with a view"}'))
print(failed_checks("I think it's about a hotel."))
print(failed_checks('{"category": "ROOM", "summary": "Write to eva@example.com"}'))
