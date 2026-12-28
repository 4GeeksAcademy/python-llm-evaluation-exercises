# `006` How Many Did It Get Right?

Trying a prompt with one message and saying "it works" isn't an evaluation. A **golden set** is a small list of cases with their correct answers, always the same one. With it you can say "it gets 7 out of 10 right", change something, and measure again.

The travel agency has prepared one in `golden.json`. The answers of the model are in `results.json`. They're in another order, and there is one missing, because that call failed.

## 📝 Instructions:

1. Look at the two files. The `id` tells you which answer belongs to each message.

2. Complete `evaluate(golden, results)`. It receives the two lists and returns two values: how many categories are right, and a list with the `id` of the ones that aren't, in the order of the golden set.

3. A message without an answer is wrong. If you leave it out, the model looks better than it is.

## 📎 Expected result:

```text
7 of 10
Wrong: [6, 9, 10]
```

## 💡 Hints:

+ First, build a dictionary that gives you the category from the `id`. Then you don't need a loop inside another one.

+ Read the messages 6, 9 and 10. The number tells you how many failed. Only reading tells you why.
