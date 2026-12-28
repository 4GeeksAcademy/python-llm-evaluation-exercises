def total_cost(calls, prices):
    return sum(call["sent"] * prices["sent"] + call["written"] * prices["written"] for call in calls) / 1_000_000


def cost_per_right(calls, prices):
    right = sum(call["right"] for call in calls)
    if right == 0:
        return None
    return total_cost(calls, prices) / right


prices = {"sent": 1, "written": 4}  # Dollars per million tokens
calls = [
    {"sent": 400, "written": 100, "right": True},
    {"sent": 500, "written": 150, "right": False},
    {"sent": 300, "written": 150, "right": True},
]
print(f"Total: ${total_cost(calls, prices):.4f}")
print(f"Per right answer: ${cost_per_right(calls, prices):.4f}")
