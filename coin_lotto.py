#!/usr/bin/env python3
#
# License: CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/deed.en
#
# Coin Lotto:  Pays out based on number of heads flipped in 6 flips.
#
# Payout schedule is designed for an average payout ratio of 0.5. That is,
# for every $64.00 bet, the average payout is $32. Minimum bet of $1.
#
# Heads    Odds     Payout for every $1 bet
#   6     1 in 64   Jackpot. Increases by $0.25390625 by each $1 bet until won.
#   5     6 in 64   $2.00
#   4     15 in 64  $0.25
#   3     20 in 64  $0
#   2     15 in 64  $0
#   1     6  in 64  $0
#   0     1  in 64  $0
#
# The jackpot is variable, but averages $16.25 per $64 bet in the long run
# assuming $1 bets. The jackpot payout is always the current jackpot total,
# regardless of the bet size.
#
# The other bets pay out $12 and $3.75 per $64 bet. Thus, the average total
# payout per $64 bet is $16.25 + $12 + $3.75 = $32, which meets our target.
import random
import sys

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

# Compute jackpot increment based on our target payout rate and fixed payouts.
occs     = [ 1, 6, 15, 20, 15, 6, 1 ]
jack_inc = 64 * pay_rate
for h in range(7):
  jack_inc -= payout_n[h] * occs[h]
jack_inc /= 64

if jack_inc <= 0.0:
  sys.exit(f"Jackpot increment {jack_inc} is not positive!")

# Count of how many times we saw 0 through 6 heads.
tot_heads = [ 0, 0, 0, 0, 0, 0, 0 ]

# The jackpot starts at 0, and grows by $0.25 with each $1 bet.
jackpot   = payout_n[6]

# Track the total amount bet, and the total paid out.
tot_bets  = 0
tot_paid  = 0

# Totals paid out for different numbers of heads showing
tot_paids = [ 0, 0, 0, 0, 0, 0, 0 ]

# Track the largest and smallest jackpot we've seen
min_jack  = 1e38
max_jack  = 0

# Resets our tracking variables.
def reset_stats():
  global tot_heads, jackpot, tot_bets, tot_paid, tot_paids, max_jack
  tot_heads = [ 0, 0, 0, 0, 0, 0, 0 ]
  tot_paids = [ 0, 0, 0, 0, 0, 0, 0 ]
  jackpot   = 0
  tot_bets  = 0
  tot_paid  = 0
  max_jack  = 0

# Flips the coin 6 times and returns how many heads were showing.
def flip_coins():
  global tot_heads
  heads = 0

  for x in range(6):
    if random.randint(0, 1) == 1:
      heads += 1

  # Record our statistics
  tot_heads[heads] += 1

  return heads

# Computes the payout based on the size of the bet and number of heads.
# Updates the jackpot as well.
def compute_jackpot_and_payout(bet, heads):
  global jackpot, tot_bets, tot_paid, tot_paids, min_jack, max_jack
  jackpot += jack_inc * bet   # Fixed amount per $1.00 bet goes to the jackpot.
  payout   = 0

  if heads == 6:                        # 6 heads wins the jackpot.
    min_jack = min(min_jack, jackpot)   # Smallest jackpot paid out
    max_jack = max(max_jack, jackpot)   # Largest jackpot paid out
    payout   = jackpot                  # Pay out the full jackpot...
    jackpot  = payout_n[heads]          # ...and then reset it.
  else:
    payout = bet * payout_n[heads]      # Fixed payout for fewer than 6 heads

  tot_bets         += bet
  tot_paid         += payout
  tot_paids[heads] += payout

  return payout

# Prints a summary of all bets since the last reset_stats call.
def print_stats():
  eff_rate = 100 * tot_paid / tot_bets
  print(f"Current jackpot:         ${jackpot:9.2f}")
  print(f"Minimum jackpot paid:    ${min_jack:9.2f}")
  print(f"Maximum jackpot paid:    ${max_jack:9.2f}")
  print(f"Total bet:               ${tot_bets:9.2f}")
  print(f"Total paid out:          ${tot_paid:9.2f}")
  print(f"Target payout rate:       {pay_rate*100:9.2f}%")
  print(f"Effective payout rate:    {eff_rate:9.2f}%")
  print("Outcomes:")

  for x in range(0,7):
    print(f"    {x} heads:   {tot_heads[x]:6} -> ${tot_paids[x]:9.2f}")

  print("")


###############################################################################

print("Running 100,000 trials with $1 bets:")
reset_stats()

for x in range(100000):
  compute_jackpot_and_payout(1.00, flip_coins())

print_stats()


print("Running 100,000 trials with $2 bets:")
reset_stats()

for x in range(100000):
  compute_jackpot_and_payout(2.00, flip_coins())

print_stats()


print("Running 100,000 trials with alternating $1 and $2 bets:")
reset_stats()

for x in range(50000):
  compute_jackpot_and_payout(1.00, flip_coins())
  compute_jackpot_and_payout(2.00, flip_coins())

print_stats()
