import json
from pathlib import Path

HERE = Path(__file__).parent
DECISION = (
    "I would keep v1. The new prompt gets 8 right instead of 7, but it breaks case 1, which is critical. "
    "Next, I would change only the sentence about urgent messages and measure again with more cases."
)


def compare(cases):
    return {
        "v1": sum(case["v1_right"] for case in cases),
        "v2": sum(case["v2_right"] for case in cases),
        "fixed": [case["id"] for case in cases if case["v2_right"] and not case["v1_right"]],
        "broken": [case["id"] for case in cases if case["v1_right"] and not case["v2_right"]],
    }


def decide(cases):
    result = compare(cases)
    breaks_critical = any(case["critical"] for case in cases if case["id"] in result["broken"])
    if result["v2"] > result["v1"] and not breaks_critical:
        return "v2"
    return "v1"


cases = json.loads((HERE / "comparison.json").read_text(encoding="utf-8"))
print(compare(cases))
print(decide(cases))
