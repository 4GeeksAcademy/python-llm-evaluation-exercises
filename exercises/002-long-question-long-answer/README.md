# `002` Long Question or Long Answer?

Two calls to the same model:

| Call | Tokens that you send | Tokens that it writes |
| ---- | -------------------- | --------------------- |
| `A` | 4000 | 50 |
| `B` | 50 | 800 |

Which one takes longer? **Before you continue**, write your prediction. If you calculate first, you won't discover what you believed.

In this example, the model reads 5000 tokens per second and writes 50. The real numbers change with each model, but reading is always much faster than writing: it reads everything at once, and writes the tokens one by one.

## 📝 Instructions:

1. Write `A` or `B` in `PREDICTION`. The tests don't check if you were right.

2. Complete `seconds(sent, written)`. Add the time that it needs to read and the time that it needs to write.

3. Click **Run** and compare the result with your prediction.

4. In `CONCLUSION`, explain in one sentence what you would shorten to get a faster answer, and why.

## 📎 Expected result:

```text
A: 1.8 s
B: 16.0 s
```

## 💡 Hints:

+ If it reads 5000 tokens per second, how many seconds does it need to read 4000?

+ A short answer isn't always better. Think about who will read it.
