# `008` Which Prompt Wins?

You changed one sentence of the prompt, and now it gets 8 out of 10 right instead of 7. Do you publish it?

It isn't so easy. The new prompt can fix three cases and **break** two that worked. And they aren't all equally important: if you confuse a person who is in the airport without a flight, one more point doesn't compensate for it.

The file `comparison.json` has the ten cases, with the result of each prompt. The `critical` ones are the cases that can't fail.

## 📝 Instructions:

1. Complete `compare(cases)`. It returns a dictionary:

   | Key | Value |
   | --- | ----- |
   | `v1` and `v2` | How many each one got right |
   | `fixed` | The `id` of the cases that `v1` got wrong and `v2` gets right |
   | `broken` | The `id` of the cases that `v1` got right and `v2` gets wrong |

2. Complete `decide(cases)`. It returns `v2` only if it gets **more** right than `v1` and it doesn't break any critical case. If not, it returns `v1`.

3. Click **Run**, and look at the case that `v2` broke.

4. In `DECISION`, write in two or three sentences which prompt you would use, with the numbers that support it, and what you would do next.

## 📎 Expected result:

```text
{'v1': 7, 'v2': 8, 'fixed': [3, 6], 'broken': [1]}
v1
```

## 💡 Hints:

+ With the same score, keep `v1`. A change that improves nothing only adds risk.

+ With ten cases, one more or one less can be chance. What would you need to be more sure?

+ Try another version of the prompt that changes **only one thing**. If you change three, you won't know which one worked.
