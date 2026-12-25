#!/usr/bin/env python3
"""Week 06: seeded weighted draw; deliberately NOT a production PoS protocol."""
import argparse, collections, random

p = argparse.ArgumentParser()
p.add_argument('--rounds', type=int, default=2000)
p.add_argument('--slash', action='store_true')
args = p.parse_args()
assert 1 <= args.rounds <= 100000
stake = {'Amina': 50, 'Bilal': 30, 'Chen': 20, 'Dalia': 10}
if args.slash:
    print('DEMO: validator Amina violated toy rules: 20 units slashed')
    stake['Amina'] -= 20
rng = random.Random(2026)
choices = rng.choices(list(stake), weights=list(stake.values()), k=args.rounds)
counts = collections.Counter(choices)
for name, amount in stake.items():
    print(f'{name:6} stake={amount:3} expected={amount/sum(stake.values()):6.1%} observed={counts[name]/args.rounds:6.1%}')
assert sum(counts.values()) == args.rounds
print('EXPECTED SHARE SUM:', sum(stake.values()), 'stake units')
print('PASS: stake-weighted selection and optional penalty modeled.')
print('CAUTION: validator selection in real chains depends on protocol and many additional checks.')
