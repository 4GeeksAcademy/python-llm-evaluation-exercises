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


def cases(*pairs):
    return [{"id": number, "category": category} for number, category in pairs]


def check(golden, results, expected):
    result = load("evaluate")(golden, results)
    assert result == expected, f"Expected {expected}, but it returned {result!r}"


@pytest.mark.it("evaluate should get 7 of 10 with the files of the exercise")
def test_files():
    golden = json.loads((HERE / "golden.json").read_text(encoding="utf-8"))
    results = json.loads((HERE / "results.json").read_text(encoding="utf-8"))
    check(golden, results, (7, [6, 9, 10]))


@pytest.mark.it("evaluate should compare by id, not by position")
def test_order():
    check(cases((1, "HOTEL"), (2, "FLIGHT")), cases((2, "FLIGHT"), (1, "HOTEL")), (2, []))


@pytest.mark.it("A message without an answer should be wrong")
def test_missing():
    check(cases((1, "HOTEL"), (2, "FLIGHT"), (3, "REFUND")), cases((3, "REFUND")), (1, [1, 2]))
    check(cases((1, "HOTEL")), [], (0, [1]))
