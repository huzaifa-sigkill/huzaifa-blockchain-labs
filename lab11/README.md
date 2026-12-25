# Lab 11: UTXO Model and Account Model

**Name:** Huzaifa Arif  
**Registration No:** 132251129  
**Course:** Introduction to Blockchain

## Summary

The same kind of payment is made in two ways: by spending an unspent output, as in Bitcoin, and by updating account balances, as in Ethereum.

**Extension:** The UTXO payment uses 700 with a fee of 50. The account payment uses 700 with a fee of 10.

## Commands

```bash
python3 solution.py
python3 -m py_compile solution.py
```

## Results

| | UTXO model | Account model |
|---|---|---|
| Alice before | one output of 1000 | balance 1000, nonce 0 |
| Sent to Bob | 700 | 700 |
| Fee | 50 | 10 |
| Alice after | change output of 250 | balance 290, nonce 1 |
| Bob after | output of 700 | balance 700 |
| Second attempt | rejected, input already spent | rejected, wrong nonce |

Check: 700 + 250 + 50 = 1000 and 290 + 700 + 10 = 1000.

## Terminal output

Output of a test run on Linux. The full text is also in [output.txt](output.txt), and the code is in [solution.py](solution.py).

```text
$ python3 solution.py
BITCOIN-LIKE: source UTXO = 1000 units; extended amount=700 fee=50
Outputs: {'tx1:0': UTXO(id='tx1:0', owner='Bob', value=700), 'tx1:1': UTXO(id='tx1:1', owner='Alice', value=250)} fee=50 change= 250
REJECTED DOUBLE-SPEND: input already spent or not found
ETHEREUM-LIKE: account balances before: {'Alice': {'balance': 1000, 'nonce': 0}, 'Bob': {'balance': 0, 'nonce': 0}}
Balances after: {'Alice': {'balance': 290, 'nonce': 1}, 'Bob': {'balance': 700, 'nonce': 0}} (10-unit illustrative fee)
REJECTED ACCOUNT REPLAY: wrong nonce or replay
PASS: UTXO ownership, account nonce and toy fees demonstrated.
WARNING: units, actual Ethereum gas calculation and signatures are simplified.
$ python3 -m py_compile solution.py
```

## Kali Linux screenshots

Code and program output:

![Lab 11 Kali screenshot 1](kali_screenshot_1.png)

## Viva

**Q1. What is a UTXO?**

It is an output of an earlier transaction that has not been spent yet. A new transaction uses it whole as an input.

**Q2. How does the sender get change?**

The transaction creates another output that belongs to the sender. Here Alice receives 250 after 700 goes to Bob and 50 is the fee.

**Q3. Why does an account need a nonce?**

It puts the sender's transactions in order and stops an accepted transaction from being applied a second time.

**Q4. How is double spending stopped in the UTXO model?**

Once an output is used it is removed from the unspent set, so a second transaction cannot find it.

**Q5. Which parts are simplified?**

There are no signatures, scripts, real addresses, gas prices or consensus. The fees are example numbers.
