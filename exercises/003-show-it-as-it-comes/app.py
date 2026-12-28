import time


def fake_stream():
    for piece in ["The", " train", " leaves", " at", " nine.", None]:
        time.sleep(0.3)
        yield piece


def show(stream):
    # Write your code here
    return ""


text = show(fake_stream())
print(f"{len(text)} characters")
