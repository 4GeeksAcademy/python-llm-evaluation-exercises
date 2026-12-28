import json
from pathlib import Path

HERE = Path(__file__).parent


def evaluate(golden, results):
    answers = {result["id"]: result["category"] for result in results}
    wrong = [case["id"] for case in golden if answers.get(case["id"]) != case["category"]]
    return len(golden) - len(wrong), wrong


golden = json.loads((HERE / "golden.json").read_text(encoding="utf-8"))
results = json.loads((HERE / "results.json").read_text(encoding="utf-8"))
right, wrong = evaluate(golden, results)
print(f"{right} of {len(golden)}")
print(f"Wrong: {wrong}")
