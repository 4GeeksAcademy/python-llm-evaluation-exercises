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


@pytest.mark.it("PREDICTION should be A or B")
def test_prediction():
    assert load("PREDICTION") in ("A", "B"), "Write your prediction, A or B, before you calculate"


@pytest.mark.it("seconds should add the time to read and the time to write")
@pytest.mark.parametrize("sent, written, expected", [(4000, 50, 1.8), (50, 800, 16.01), (0, 100, 2), (10000, 0, 2)])
def test_seconds(sent, written, expected):
    result = load("seconds")(sent, written)
    assert result == pytest.approx(expected), f"For {sent} and {written}, expected {expected}, but it returned {result!r}"


@pytest.mark.it("CONCLUSION should be a complete sentence")
def test_conclusion():
    assert len(load("CONCLUSION").split()) >= 8, "Explain what you would shorten, and why"
