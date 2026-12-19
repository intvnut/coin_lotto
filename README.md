# Coin Lotto

This is a quick demo program I whipped up for a Quora comment [here](https://www.quora.com/What-is-the-difference-between-flipping-a-coin-and-using-a-yes-or-no-generator/answer/Steven-Haddock?comment_id=528629253&comment_type=2).

This example shows how to get an average payout in a lottery with a mix
of fixed prizes and a variable jackpot.

Example output:

```
Running 100,000 trials with $1 bets:
Current jackpot:         $    30.47
Maximum jackpot:         $   114.00
Total bet:               $100000.00
Total paid:              $ 50197.16
Target payout rate:           50.00%
Effective payout rate:        50.20%
Outcomes:
    0 heads:     1545 -> $     0.00
    1 heads:     9375 -> $     0.00
    2 heads:    23609 -> $     0.00
    3 heads:    30947 -> $     0.00
    4 heads:    23500 -> $  5875.00
    5 heads:     9481 -> $  7110.75
    6 heads:     1543 -> $ 25360.16

Running 100,000 trials with $2 bets:
Current jackpot:         $     7.11
Maximum jackpot:         $   249.34
Total bet:               $200000.00
Total paid:              $100297.14
Target payout rate:           50.00%
Effective payout rate:        50.15%
Outcomes:
    0 heads:     1529 -> $     0.00
    1 heads:     9547 -> $     0.00
    2 heads:    23187 -> $     0.00
    3 heads:    31335 -> $     0.00
    4 heads:    23430 -> $  5857.50
    5 heads:     9452 -> $  7089.00
    6 heads:     1520 -> $ 50774.14

Running 100,000 trials with alternating $1 and $2 bets:
Current jackpot:         $     6.60
Maximum jackpot:         $   193.98
Total bet:               $150000.00
Total paid:              $ 74944.59
Target payout rate:           50.00%
Effective payout rate:        49.96%
Outcomes:
    0 heads:     1523 -> $     0.00
    1 heads:     9468 -> $     0.00
    2 heads:    23347 -> $     0.00
    3 heads:    31247 -> $     0.00
    4 heads:    23461 -> $  5865.25
    5 heads:     9325 -> $  6993.75
    6 heads:     1629 -> $ 38079.34
```

If you want to watch trials one at a time, you can write your own main that
invokes the functions that implement the Coin Lotto.
