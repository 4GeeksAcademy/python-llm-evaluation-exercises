# `003` Show It as It Comes

If you wait for the complete answer before you show it, all the advantage of streaming is lost. But you also need the complete text at the end, to save it or check it.

And be careful: the last pieces of a real stream can be `None`, because they bring other information, not text.

## 📝 Instructions:

1. Complete `show(stream)`. It prints each piece as soon as it arrives, all of them in the same line.

2. Ignore the pieces that are `None`.

3. When it ends, it prints one line break and returns the complete text.

## 📎 Expected result:

```text
The train leaves at nine.
25 characters
```

## 💡 Hints:

+ `print` has two parameters that you need here: `end` changes the line break, and `flush=True` shows the text immediately.

+ Without `flush`, Python can keep the pieces and show them all together at the end. That is exactly what you want to avoid.
