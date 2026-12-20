# Coin Lotto

This is a quick demo program I whipped up for a Quora comment [here](https://www.quora.com/What-is-the-difference-between-flipping-a-coin-and-using-a-yes-or-no-generator/answer/Steven-Haddock?comment_id=528629253&comment_type=2).

This example shows how to get an average payout in a lottery with a mix
of fixed prizes and a variable jackpot.

Example output:

```
Running 100,000 trials with $1 bets:
Current jackpot:         $    26.41
Maximum jackpot:         $    97.25
Total bet:               $100000.00
Total paid out:          $ 50266.47
Target payout rate:           50.00%
Effective payout rate:        50.27%
Outcomes:
    0 heads:     1545 -> $     0.00
    1 heads:     9421 -> $     0.00
    2 heads:    23365 -> $     0.00
    3 heads:    31103 -> $     0.00
    4 heads:    23441 -> $  5860.25
    5 heads:     9521 -> $ 19042.00
    6 heads:     1604 -> $ 25364.22

Running 100,000 trials with $2 bets:
Current jackpot:         $     4.06
Maximum jackpot:         $   274.73
Total bet:               $200000.00
Total paid out:          $ 99476.19
Target payout rate:           50.00%
Effective payout rate:        49.74%
Outcomes:
    0 heads:     1580 -> $     0.00
    1 heads:     9463 -> $     0.00
    2 heads:    23594 -> $     0.00
    3 heads:    31264 -> $     0.00
    4 heads:    23318 -> $ 11659.00
    5 heads:     9260 -> $ 37040.00
    6 heads:     1521 -> $ 50777.19

Running 100,000 trials with alternating $1 and $2 bets:
Current jackpot:         $     3.55
Maximum jackpot:         $   202.87
Total bet:               $150000.00
Total paid out:          $ 74808.63
Target payout rate:           50.00%
Effective payout rate:        49.87%
Outcomes:
    0 heads:     1526 -> $     0.00
    1 heads:     9436 -> $     0.00
    2 heads:    23335 -> $     0.00
    3 heads:    31199 -> $     0.00
    4 heads:    23701 -> $  8892.25
    5 heads:     9283 -> $ 27834.00
    6 heads:     1520 -> $ 38082.38

```

If you want to watch trials one at a time, you can write your own main that
invokes the functions that implement the Coin Lotto.
