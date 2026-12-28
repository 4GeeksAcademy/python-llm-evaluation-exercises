import json

CATEGORIES = ["FLIGHT", "HOTEL", "REFUND"]


def failed_checks(answer):
    # Write your code here
    pass


print(failed_checks('{"category": "HOTEL", "summary": "Wants a room with a view"}'))
print(failed_checks("I think it's about a hotel."))
print(failed_checks('{"category": "ROOM", "summary": "Write to eva@example.com"}'))
