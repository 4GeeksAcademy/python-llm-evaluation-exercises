# `005` Is It Right?

An answer can follow all the rules and be wrong. If a customer asks for their money back and the model answers `HOTEL`, the format is perfect and the message goes to the wrong person.

To know if it's right, somebody has to write the correct answer first. For the category it's easy: it's the same or it isn't. For a summary, two good texts can be different, so we'll check only that it mentions what matters.

## 📝 Instructions:

1. Complete `score(expected, answer)`. It returns a dictionary with three values, `True` or `False`:

   | Key | It's `True` when |
   | --- | ---------------- |
   | `category` | Both categories are the same |
   | `urgent` | Both values are the same |
   | `summary` | The summary contains **all** the words of `must_mention`, in uppercase or lowercase |

## 📎 Expected result:

```text
{'category': True, 'urgent': False, 'summary': True}
```

## 💡 Hints:

+ `all(...)` is `True` when all its values are. You can give it one comparison for each word.

+ This check is simple, and it makes mistakes: "no refund" also contains "refund". Remember that when you read your results.
