PREDICTION = "B"
CONCLUSION = "I would ask for a shorter answer, because the model writes its tokens one by one and that takes most of the time"

READ_PER_SECOND = 5000
WRITTEN_PER_SECOND = 50


def seconds(sent, written):
    return sent / READ_PER_SECOND + written / WRITTEN_PER_SECOND


print(f"A: {seconds(4000, 50):.1f} s")
print(f"B: {seconds(50, 800):.1f} s")
