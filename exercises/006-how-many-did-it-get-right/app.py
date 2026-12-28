import json
from pathlib import Path

HERE = Path(__file__).parent


def evaluate(golden, results):
    # Write your code here
    return 0, []


golden = json.loads((HERE / "golden.json").read_text(encoding="utf-8"))
results = json.loads((HERE / "results.json").read_text(encoding="utf-8"))
right, wrong = evaluate(golden, results)
print(f"{right} of {len(golden)}")
print(f"Wrong: {wrong}")
