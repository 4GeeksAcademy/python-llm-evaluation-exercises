import importlib.util
import sys
import time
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


def stream(wait, pieces, between):
    time.sleep(wait)
    for piece in pieces:
        yield piece
        time.sleep(between)


@pytest.mark.it("measure should return the complete text")
def test_text():
    result = load("measure")(stream(0, ["Good", " ", "morning"], 0))
    assert result["text"] == "Good morning", f"It returned {result['text']!r}"


@pytest.mark.it("first should be the time until the first piece, and total the time until the end")
def test_times():
    result = load("measure")(stream(0.2, ["a", "b", "c"], 0.2))
    assert 0.18 <= result["first"] < 0.36, f"The first piece took 0.2 s, but you measured {result['first']:.2f}"
    assert 0.76 <= result["total"] < 1.4, f"The complete answer took 0.8 s, but you measured {result['total']:.2f}"


@pytest.mark.it("Without pieces, first should be None")
def test_empty():
    result = load("measure")(stream(0.1, [], 0))
    assert result["first"] is None, f"Expected None, but it was {result['first']!r}"
    assert result["text"] == ""
