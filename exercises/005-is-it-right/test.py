import importlib.util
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


EXPECTED = {"category": "REFUND", "urgent": False, "must_mention": ["hotel", "Rome"]}
RIGHT = {"category": "REFUND", "urgent": False, "summary": "Wants a refund for a hotel in Rome"}


def check(change, wrong):
    result = load("score")(EXPECTED, {**RIGHT, **change})
    expected = {key: key != wrong for key in ("category", "urgent", "summary")}
    assert result == expected, f"With {change or 'the right answer'}, expected {expected}, but it returned {result!r}"


@pytest.mark.it("A right answer should have three True values")
def test_right():
    check({}, None)


@pytest.mark.it("Each value should depend only on its own field")
@pytest.mark.parametrize("change, wrong", [({"category": "HOTEL"}, "category"), ({"urgent": True}, "urgent"), ({"summary": "Wants a refund"}, "summary")])
def test_wrong(change, wrong):
    check(change, wrong)


@pytest.mark.it("The summary needs all the words, in uppercase or lowercase")
def test_words():
    check({"summary": "ROME: money back for the HOTEL"}, None)
    check({"summary": "A hotel in Paris"}, "summary")
