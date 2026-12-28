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


PRICES = {"sent": 2, "written": 10}


def call(sent, written, right):
    return {"sent": sent, "written": written, "right": right}


@pytest.mark.it("total_cost should use a different price for each type of token")
def test_total():
    total_cost = load("total_cost")
    result = total_cost([call(1_000_000, 0, True), call(500_000, 300_000, False)], PRICES)
    assert result == pytest.approx(6), f"Expected 6, but it returned {result!r}"
    assert total_cost([], PRICES) == 0, "Without calls, the cost is 0"


@pytest.mark.it("cost_per_right should also count what the wrong answers cost")
def test_per_right():
    calls = [call(1_000_000, 0, True), call(1_000_000, 0, False), call(0, 200_000, True)]
    result = load("cost_per_right")(calls, PRICES)
    assert result == pytest.approx(3), f"They cost 6 and 2 are right, so expected 3, but it returned {result!r}"


@pytest.mark.it("Without right answers, cost_per_right should return None")
def test_nothing_right():
    cost_per_right = load("cost_per_right")
    try:
        result = cost_per_right([call(100, 100, False)], PRICES)
    except ZeroDivisionError:
        pytest.fail("Without right answers it divides by zero. It should return None")
    assert result is None, f"Expected None, but it returned {result!r}"
