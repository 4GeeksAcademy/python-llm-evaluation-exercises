import time


def fake_stream():
    time.sleep(0.3)
    for piece in ["Hello,", " how", " are", " you?"]:
        yield piece
        time.sleep(0.075)


def measure(stream):
    start = time.perf_counter()
    first = None
    text = ""
    for piece in stream:
        if first is None:
            first = time.perf_counter() - start
        text += piece
    return {"text": text, "first": first, "total": time.perf_counter() - start}


result = measure(fake_stream())
print(result["text"])
print(f"First: {result['first']:.1f} s")
print(f"Total: {result['total']:.1f} s")
