# `007` The Price of Being Right

Two models did the same work. The first one costs less for each call. But when an answer is wrong, a person has to do the work again.

That's why the total cost isn't enough. The most useful number is what each **right** answer costs.

You pay for the tokens that you send and for the ones that the model writes, and the second ones are more expensive. Prices are given per million tokens. The ones in this exercise are invented.

## 📝 Instructions:

1. Complete `total_cost(calls, prices)`. For each call, multiply `sent` and `written` by their prices, `prices["sent"]` and `prices["written"]`, and divide by one million.

2. Complete `cost_per_right(calls, prices)`. It divides the total cost of **all** the calls by the number of right answers. The wrong ones are paid too.

3. If there are no right answers, it returns `None`.

## 📎 Expected result:

```text
Total: $0.0028
Per right answer: $0.0014
```

## 💡 Hints:

+ Python lets you write one million as `1_000_000`.

+ Do you use `total_cost` inside `cost_per_right`? If the prices change one day, you'll only have one place to correct.
