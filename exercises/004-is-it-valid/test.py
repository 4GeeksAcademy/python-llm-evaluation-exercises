import importlib.util
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).parent


def load(name):
    """Load one name from the student's app.py."""
    spec = importlib.util.spec_from_file_location("student_app", HERE / "app.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["student_app"] = module
    try:
        spec.loader.exec_module(module)
    except Exception as error:
        pytest.fail(f"app.py stops with {type(error).__name__}: {error}")
    assert hasattr(module, name), f"app.py needs something called {name}"
    return getattr(module, name)


def check(answer, expected):
    result = load("failed_checks")(answer)
    assert result == expected, f"For {answer[:80]!r}, expected {expected}, but it returned {result!r}"


@pytest.mark.it("A valid answer should have no failed checks")
@pytest.mark.parametrize("category, summary", [("FLIGHT", "A"), ("HOTEL", "A" * 60), ("REFUND", "Wants the money back")])
def test_valid(category, summary):
    check(json.dumps({"category": category, "summary": summary}), [])


@pytest.mark.it("An answer that isn't an object in JSON should only fail json")
@pytest.mark.parametrize("answer", ["Hello", "", "[1, 2]", '{"category": "HOT'])
def test_json(answer):
    check(answer, ["json"])


@pytest.mark.it("Each rule should have its own check")
@pytest.mark.parametrize(
    "data, expected",
    [
        ({"category": "hotel", "summary": "Room"}, ["category"]),
        ({"category": "HOTEL", "summary": ""}, ["length"]),
        ({"category": "HOTEL", "summary": "A" * 61}, ["length"]),
        ({"category": "HOTEL", "summary": "Write to me@example.com"}, ["privacy"]),
        ({"category": "TRAIN", "summary": "@" * 70}, ["category", "length", "privacy"]),
        ({}, ["category", "length"]),
    ],
)
def test_rules(data, expected):
    check(json.dumps(data), expected)
