# Lab 05: Proof-of-Work Search with Three Different Headers

**Name:** Huzaifa Arif  
**Registration No:** 132251129  
**Course:** Introduction to Blockchain

## Summary

The program keeps increasing a nonce until the SHA-256 hash of the block header starts with the required number of zeros. It then puts different data beside the same nonce to show that the old proof no longer matches.

**Extension:** The `--data` option lets difficulty 3 be tried on three different headers (C-010, C-011, C-012). Each header needs its own nonce.

## Commands

```bash
python3 solution.py --difficulty 1
python3 solution.py --difficulty 2
python3 solution.py --difficulty 3 --data "issue certificate C-010"
python3 solution.py --difficulty 3 --data "issue certificate C-011"
python3 solution.py --difficulty 3 --data "issue certificate C-012"
python3 solution.py --difficulty 4
```

## Results

| Difficulty | Data | Nonce | Attempts |
|---|---|---|---|
| 1 | C-001 | 47 | 48 |
| 2 | C-001 | 161 | 162 |
| 3 | C-010 | 233 | 234 |
| 3 | C-011 | 4721 | 4722 |
| 3 | C-012 | 1278 | 1279 |
| 4 | C-001 | 54708 | 54709 |

## Terminal output

Output of a test run on Linux. The full text is also in [output.txt](output.txt), and the code is in [solution.py](solution.py).

```text
$ python3 solution.py --difficulty 1
BLOCK HEADER DATA: issue certificate C-001
difficulty=1 nonce=47 attempts=48 elapsed=0.000s
VALID HASH: 0628d1fe1f42e0896efafdaf1063a7e2be78cd36e2c56a55b6362d28ca1f9047
CHANGED DATA WITH OLD NONCE: c3f0fb3f72ee49c7fb778e1a06c8eef1799f9672580dca486040b25e2e1b6435
PASS: a valid nonce was found; changing data invalidates old block hash.
CAUTION: this is a tiny PoW analogy, not Bitcoin security.
$ python3 solution.py --difficulty 2
BLOCK HEADER DATA: issue certificate C-001
difficulty=2 nonce=161 attempts=162 elapsed=0.000s
VALID HASH: 00775e9c5722bec511b3d66fa93a7ee5352d0aaba107cec1a57401f26e81ac82
CHANGED DATA WITH OLD NONCE: 2e3b6a1e44b52cc5e03ef7ebb7771552dc2a42187c944e8a32adcde3ca59c13a
PASS: a valid nonce was found; changing data invalidates old block hash.
CAUTION: this is a tiny PoW analogy, not Bitcoin security.
$ python3 solution.py --difficulty 3 --data "issue certificate C-010"
BLOCK HEADER DATA: issue certificate C-010
difficulty=3 nonce=233 attempts=234 elapsed=0.001s
VALID HASH: 00089149dbcba0455f7eabe67c2d22724e3ea1844d76d9ead0ff4a307dab0b3f
CHANGED DATA WITH OLD NONCE: 7fee0c9e43120cfddb23c2dafb029983356dc33541b655c63fededc91d350cc6
PASS: a valid nonce was found; changing data invalidates old block hash.
CAUTION: this is a tiny PoW analogy, not Bitcoin security.
$ python3 solution.py --difficulty 3 --data "issue certificate C-011"
BLOCK HEADER DATA: issue certificate C-011
difficulty=3 nonce=4721 attempts=4722 elapsed=0.011s
VALID HASH: 0009180a0fbac1104aa4bb6d6bc58ed6dea819def1cbdec21c4ce96bfca5c9b5
CHANGED DATA WITH OLD NONCE: 2ff5a6aa1f7e10b5f372594a73038144135c3fa0b938ce8d6c951ff6f9e45e63
PASS: a valid nonce was found; changing data invalidates old block hash.
CAUTION: this is a tiny PoW analogy, not Bitcoin security.
$ python3 solution.py --difficulty 3 --data "issue certificate C-012"
BLOCK HEADER DATA: issue certificate C-012
difficulty=3 nonce=1278 attempts=1279 elapsed=0.003s
VALID HASH: 000bc06798237bc1aea4f278cc5033db75a55108f8e1c281a45e9fa5b10a53fb
CHANGED DATA WITH OLD NONCE: 554c4ad90d0c58e21192ea3a53eb1588ec22e7bf4ee30b5e38bf2b4fb0d34aec
PASS: a valid nonce was found; changing data invalidates old block hash.
CAUTION: this is a tiny PoW analogy, not Bitcoin security.
$ python3 solution.py --difficulty 4
BLOCK HEADER DATA: issue certificate C-001
difficulty=4 nonce=54708 attempts=54709 elapsed=0.127s
VALID HASH: 000080cc728aa85c119f2f09828d630775a24c1c283e8c3dbed6d3b433e67a54
CHANGED DATA WITH OLD NONCE: 15148ae3ae9ebb05662dd61f17186b39038820199e7507a03d4bc7acc66c994a
PASS: a valid nonce was found; changing data invalidates old block hash.
CAUTION: this is a tiny PoW analogy, not Bitcoin security.
```

## Viva

**Q1. Why is checking a proof cheaper than finding it?**

To check, a node hashes the header once with the given nonce. To find it, the miner has to try nonces one after another, because there is no way to predict which one gives enough zeros.

**Q2. Why does a network adjust its difficulty?**

The total mining power goes up and down. Raising or lowering the difficulty keeps the average time between blocks close to the target.

**Q3. Does this lab prove that Bitcoin is secure?**

No. It shows only the puzzle. Real security also depends on many independent miners, the longest valid chain rule, network propagation and the cost of an attack.

**Q4. How much harder is one more zero?**

About 16 times on average, since each hex digit has 16 possible values. A single run can still be lucky or unlucky.

**Q5. Why does the old nonce fail when the data changes?**

The data is part of the hashed header, so any edit produces a new, unrelated hash that will almost certainly miss the target.
