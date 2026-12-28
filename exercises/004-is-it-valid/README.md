# `004` Is It Valid?

A travel agency uses a language model to classify its messages. Before you ask if an answer is **right**, there is an easier question: does it follow the rules that we gave?

You don't need a person or another model to check that. Some lines of code are enough, they cost nothing, and they always give the same result.

## 📝 Instructions:

1. Complete `failed_checks(answer)`. It receives the text of the answer and returns a list with the names of the checks that fail, in this order:

   | Name | Rule |
   | ---- | ---- |
   | `json` | The answer is JSON with an object. If it isn't, don't check anything else |
   | `category` | It's `FLIGHT`, `HOTEL` or `REFUND` |
   | `length` | `summary` has between 1 and 60 characters |
   | `privacy` | `summary` doesn't contain `@`: it could be an email address |

2. If a key is missing, its check fails: `category` for the category, and `length` for the summary.

## 📎 Expected result:

```text
[]
['json']
['category', 'privacy']
```

## 💡 Hints:

+ `json.loads` raises `json.JSONDecodeError` when the text isn't JSON. A text like `[1, 2]` is JSON, but it isn't an object.

+ `data.get("summary", "")` avoids a `KeyError`, and an empty text already fails the length check.
