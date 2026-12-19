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
# 0 - 3   42 in 64  $0
#
# The jackpot is variable, but averages $16.25 per $64 bet in the long run
# assuming $1 bets. The jackpot payout is always the current jackpot total,
# regardless of the bet size.
#
# The other bets pay out $12 and $3.75 per $64 bet. Thus, the average total
# payout per $64 bet is $16.25 + $12 + $3.75 = $32, which meets our target.
import random

# Compute jackpot increment based on our target payout rate at fixed payouts.
pay_rate = 0.50   # Ratio of dollars paid out over dollars bet
payout_5 = 2.00   # Fixed payout on 5 heads, in dollars
payout_4 = 0.25   # Fixed payout on 4 heads, in dollars
jack_inc = (64 * pay_rate - (payout_5 * 6 + payout_4 * 15)) / 64
#print(f"jack_inc = ${jack_inc:10.7f}")

# Count of how many times we saw 0 through 6 heads.
tot_heads = [ 0, 0, 0, 0, 0, 0, 0 ]

# The jackpot starts at 0, and grows by $0.25 with each $1 bet.
jackpot  = 0

# Track the total amount bet, and the total paid out.
tot_bets = 0
tot_paid = 0
tot_jack = 0

# Track the largest jackpot we've seen
max_jack = 0

# Resets our tracking variables.
def reset_stats():
  global tot_heads
  global jackpot
  global tot_bets
  global tot_paid
  global tot_jack
  global max_jack
  tot_heads = [ 0, 0, 0, 0, 0, 0, 0 ]
  jackpot   = 0
  tot_bets  = 0
  tot_paid  = 0
  tot_jack  = 0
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
  global jackpot
  global tot_bets
  global tot_paid
  global tot_jack
  global max_jack
  jackpot += jack_inc * bet # Fixed amount per $1.00 bet goes to the jackpot
  payout = 0

  if max_jack < jackpot:
    max_jack = jackpot

  if heads == 6:
    tot_jack += jackpot
    payout    = jackpot
    jackpot   = 0
  elif heads == 5:
    payout = bet * payout_5 # Fixed payout for 5 heads
  elif heads == 4:
    payout = bet * payout_4 # Fixed payout for 4 heads

  tot_bets += bet
  tot_paid += payout

  return payout

def print_stats():
  eff_rate = 100 * tot_paid / tot_bets
  print(f"Current jackpot:         ${jackpot:9.2f}")
  print(f"Maximum jackpot:         ${max_jack:9.2f}")
  print(f"Total bet:               ${tot_bets:9.2f}")
  print(f"Total paid out:          ${tot_paid:9.2f}")
  print(f"Target payout rate:       {pay_rate*100:9.2f}%")
  print(f"Effective payout rate:    {eff_rate:9.2f}%")
  print("Outcomes:")

  for x in range(0,7):
    payout = 0
    if x == 4:
      payout = tot_heads[x] * 0.25
    elif x == 5:
      payout = tot_heads[x] * 0.75
    elif x == 6:
      payout = tot_jack
    print(f"    {x} heads:   {tot_heads[x]:6} -> ${payout:9.2f}")

  print("")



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
