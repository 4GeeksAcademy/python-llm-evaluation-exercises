# `001` The First Word

Two chatbots take the same time to answer: one second. The first one shows nothing until the end. The second one starts to write almost immediately. Everybody says that the second one is faster.

That's why we measure two times: how long the **first piece** takes, and how long the **complete answer** takes.

In this LearnPack, the language models are fake. A stream is a generator that gives the text piece by piece, with small waits.

## 📝 Instructions:

1. Complete `measure(stream)`. It returns a dictionary with three keys:

   | Key | Value |
   | --- | ----- |
   | `text` | All the pieces together |
   | `first` | The seconds until the first piece |
   | `total` | The seconds until the end |

2. If the stream gives nothing, `first` is `None`.

## 📎 Expected result:

```text
Hello, how are you?
First: 0.3 s
Total: 0.6 s
```

## 💡 Hints:

+ `time.perf_counter()` is a very precise stopwatch. Subtract two of its values to get the seconds between them.

+ A generator starts to work when you ask it for the first piece. Start the stopwatch before the loop.

+ Only the first piece changes `first`. How do you know that you haven't saved it yet?
