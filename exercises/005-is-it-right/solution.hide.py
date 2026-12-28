def score(expected, answer):
    summary = answer["summary"].lower()
    return {
        "category": answer["category"] == expected["category"],
        "urgent": answer["urgent"] == expected["urgent"],
        "summary": all(word.lower() in summary for word in expected["must_mention"]),
    }


expected = {"category": "FLIGHT", "urgent": True, "must_mention": ["Lisbon", "suitcase"]}
answer = {"category": "FLIGHT", "urgent": False, "summary": "Lost suitcase on a flight to Lisbon"}
print(score(expected, answer))
