import time


def fake_stream():
    time.sleep(0.3)
    for piece in ["Hello,", " how", " are", " you?"]:
        yield piece
        time.sleep(0.075)


def measure(stream):
    # Write your code here
    return {"text": "", "first": 0, "total": 0}


result = measure(fake_stream())
print(result["text"])
print(f"First: {result['first']:.1f} s")
print(f"Total: {result['total']:.1f} s")
