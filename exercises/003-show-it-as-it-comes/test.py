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


class Screen:
    """A fake terminal: the text is only visible after a flush."""

    def __init__(self):
        self.waiting = ""
        self.visible = ""

    def write(self, text):
        self.waiting += text

    def flush(self):
        self.visible += self.waiting
        self.waiting = ""


def run(monkeypatch, pieces):
    """Return the result, what was visible before each piece, and everything that was printed."""
    show = load("show")
    screen = Screen()
    seen = []

    def stream():
        for piece in pieces:
            seen.append(screen.visible)
            yield piece

    with monkeypatch.context() as patch:
        patch.setattr(sys, "stdout", screen)
        result = show(stream())
    return result, seen, screen.visible + screen.waiting


@pytest.mark.it("show should return the complete text, without the None pieces")
def test_text(monkeypatch):
    result, _, _ = run(monkeypatch, ["Good", None, " night", None])
    assert result == "Good night", f"It returned {result!r}"


@pytest.mark.it("Each piece should be visible before the next one arrives")
def test_immediately(monkeypatch):
    _, seen, _ = run(monkeypatch, ["One", " two", " three"])
    assert seen == ["", "One", "One two"], f"Before each piece, the screen showed {seen}. Did you use flush=True?"


@pytest.mark.it("It should print one line, with a line break only at the end")
def test_one_line(monkeypatch):
    _, _, printed = run(monkeypatch, ["One", " two", None])
    assert printed == "One two\n", f"It printed {printed!r}"
