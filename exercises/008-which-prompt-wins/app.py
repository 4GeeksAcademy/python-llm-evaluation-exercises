import json
from pathlib import Path

HERE = Path(__file__).parent
DECISION = ""


def compare(cases):
    # Write your code here
    pass


def decide(cases):
    # Write your code here
    pass


cases = json.loads((HERE / "comparison.json").read_text(encoding="utf-8"))
print(compare(cases))
print(decide(cases))
