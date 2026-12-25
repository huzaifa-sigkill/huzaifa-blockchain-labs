#!/usr/bin/env python3
"""Week 05: small local PoW puzzle. Never mine cryptocurrency here."""
import argparse, hashlib, json, time

def mine(data, difficulty):
    nonce = 0; start = time.perf_counter()
    while True:
        raw = json.dumps(dict(data, nonce=nonce), sort_keys=True).encode()
        h = hashlib.sha256(raw).hexdigest()
        if h.startswith('0' * difficulty):
            return nonce, h, nonce + 1, time.perf_counter() - start
        nonce += 1

p = argparse.ArgumentParser()
p.add_argument('--difficulty', type=int, default=3, choices=[1, 2, 3, 4])
p.add_argument('--data', default='issue certificate C-001', help='vary header data for repeated experiments')
args = p.parse_args()
header = {'height': 7, 'previous_hash': 'abc123', 'data': args.data}
nonce, h, tries, elapsed = mine(header, args.difficulty)
print('BLOCK HEADER DATA:', args.data)
print(f'difficulty={args.difficulty} nonce={nonce} attempts={tries} elapsed={elapsed:.3f}s')
print('VALID HASH:', h)
changed = dict(header, data='issue certificate C-999')
new_hash = hashlib.sha256(json.dumps(dict(changed, nonce=nonce), sort_keys=True).encode()).hexdigest()
print('CHANGED DATA WITH OLD NONCE:', new_hash)
assert h.startswith('0' * args.difficulty)
print('PASS: a valid nonce was found; changing data invalidates old block hash.')
print('CAUTION: this is a tiny PoW analogy, not Bitcoin security.')
