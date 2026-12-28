def score(expected, answer):
    # Write your code here
    pass


expected = {"category": "FLIGHT", "urgent": True, "must_mention": ["Lisbon", "suitcase"]}
answer = {"category": "FLIGHT", "urgent": False, "summary": "Lost suitcase on a flight to Lisbon"}
print(score(expected, answer))
