import time


def fake_stream():
    for piece in ["The", " train", " leaves", " at", " nine.", None]:
        time.sleep(0.3)
        yield piece


def show(stream):
    text = ""
    for piece in stream:
        if piece is not None:
            print(piece, end="", flush=True)
            text += piece
    print()
    return text


text = show(fake_stream())
print(f"{len(text)} characters")
