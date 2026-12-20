# Coin Lotto

This is a quick demo program I whipped up for a Quora comment [here](https://www.quora.com/What-is-the-difference-between-flipping-a-coin-and-using-a-yes-or-no-generator/answer/Steven-Haddock?comment_id=528629253&comment_type=2).

This example shows how to get an average payout in a lottery with a mix
of fixed prizes and a variable jackpot.

Example output:

```
Running 100,000 trials with $1 bets:
Current jackpot:         $    14.22
Minimum jackpot paid:    $     0.25
Maximum jackpot paid:    $   122.89
Total bet:               $100000.00
Total paid out:          $ 49740.16
Target payout rate:           50.00%
Effective payout rate:        49.74%
Outcomes:
    0 heads:     1598 -> $     0.00
    1 heads:     9387 -> $     0.00
    2 heads:    23787 -> $     0.00
    3 heads:    30938 -> $     0.00
    4 heads:    23487 -> $  5871.75
    5 heads:     9246 -> $ 18492.00
    6 heads:     1557 -> $ 25376.41

Running 100,000 trials with $2 bets:
Current jackpot:         $    13.71
Minimum jackpot paid:    $     0.25
Maximum jackpot paid:    $   221.91
Total bet:               $200000.00
Total paid out:          $100667.04
Target payout rate:           50.00%
Effective payout rate:        50.33%
Outcomes:
    0 heads:     1587 -> $     0.00
    1 heads:     9514 -> $     0.00
    2 heads:    23199 -> $     0.00
    3 heads:    31198 -> $     0.00
    4 heads:    23415 -> $ 11707.50
    5 heads:     9548 -> $ 38192.00
    6 heads:     1539 -> $ 50767.54

Running 100,000 trials with alternating $1 and $2 bets:
Current jackpot:         $    50.78
Minimum jackpot paid:    $     0.25
Maximum jackpot paid:    $   186.88
Total bet:               $150000.00
Total paid out:          $ 74711.16
Target payout rate:           50.00%
Effective payout rate:        49.81%
Outcomes:
    0 heads:     1543 -> $     0.00
    1 heads:     9428 -> $     0.00
    2 heads:    23485 -> $     0.00
    3 heads:    31254 -> $     0.00
    4 heads:    23433 -> $  8770.00
    5 heads:     9274 -> $ 27906.00
    6 heads:     1583 -> $ 38035.16
```

If you want to watch trials one at a time, you can write your own main that
invokes the functions that implement the Coin Lotto.

And if you want to tweak the payout schedule, it's initialized here at the
top. The jackpot increment is computed based on the fixed payouts and the
target payout rate as a value that should be in the range [0.0, 1.0].

```
# Our target payout rate (0 to 1) and our fixed payout schedule.
pay_rate = 0.50   # Ratio of dollars paid out over dollars bet
payout_n = [
  0.00,           # Fixed payout on 0 heads, in dollars
  0.00,           # Fixed payout on 1 heads, in dollars
  0.00,           # Fixed payout on 2 heads, in dollars
  0.00,           # Fixed payout on 3 heads, in dollars
  0.25,           # Fixed payout on 4 heads, in dollars
  2.00,           # Fixed payout on 5 heads, in dollars
  0.00            # Initial value of the jackpot after a win.
]
```

The final row in `payout_n` is interesting. It sets the _minimum_ jackpot
that will be awarded. This is the amount the jackpot resets to. By default
it's $0.00.

If you set this number larger than $0.00, you'll notice that the lotto
doesn't quite meet its payout rate when you mix in bets that aren't $1.00.
This is due to the fact that the jackpot payout doesn't change with the size
of the bet.

The code that computes the jackpot increment assumes all fixed payouts scale
with the size of the bet, including the initial value of the jackpot. Because
the initial value of the jackpot doesn't get scaled based on the size of the
bet, the jackpot increment will be a little off when a different-sized bet
wins the jackpot.

The effect is small, but real.
