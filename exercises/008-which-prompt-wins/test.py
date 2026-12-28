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


def case(number, v1, v2, critical=False):
    return {"id": number, "message": "Test", "critical": critical, "v1_right": v1, "v2_right": v2}


@pytest.mark.it("compare should count the right answers, and say which cases changed")
def test_compare():
    result = load("compare")([case(1, True, True), case(2, False, True), case(3, True, False), case(4, False, False), case(5, False, True)])
    expected = {"v1": 2, "v2": 3, "fixed": [2, 5], "broken": [3]}
    assert result == expected, f"Expected {expected}, but it returned {result!r}"


@pytest.mark.it("decide should choose v2 only when it improves without breaking a critical case")
@pytest.mark.parametrize(
    "cases, expected, reason",
    [
        ([case(1, False, True), case(2, True, True, True)], "v2", "v2 gets more right and breaks nothing"),
        ([case(1, False, True), case(2, False, True), case(3, True, False)], "v2", "the broken case isn't critical"),
        ([case(1, False, True), case(2, False, True), case(3, True, False, True)], "v1", "v2 breaks a critical case"),
        ([case(1, False, True), case(2, True, False)], "v1", "both get the same number right"),
        ([case(1, True, True), case(2, True, False)], "v1", "v2 gets fewer right"),
        ([case(1, False, True), case(2, False, False, True)], "v2", "v1 already failed the critical case, so v2 didn't break it"),
    ],
)
def test_decide(cases, expected, reason):
    result = load("decide")(cases)
    assert result == expected, f"Expected {expected!r}, because {reason}, but it returned {result!r}"


@pytest.mark.it("DECISION should explain your decision with numbers")
def test_decision():
    decision = load("DECISION")
    assert len(decision.split()) >= 20, "Explain your decision in two or three sentences"
    assert any(character.isdigit() for character in decision), "Support your decision with the numbers of the comparison"
