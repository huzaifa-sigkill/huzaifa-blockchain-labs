# Lab 12: Replay Attack and Defence

**Name:** Huzaifa Arif  
**Registration No:** 132251129  
**Course:** Introduction to Blockchain

## Summary

The same payment instruction is sent twice to a weak ledger and to a safer one. The safer ledger tracks a nonce for each sender.

**Extension:** The safer ledger also checks that the sender and the recipient both exist, so a transfer to Mallory is refused.

## Commands

```bash
python3 solution.py
python3 -m py_compile solution.py
```

## Results

| Ledger | Alice | Bob | Second instruction |
|---|---|---|---|
| Unsafe | 20 | 80 | accepted again |
| Safer | 60 | 40 | rejected by nonce |
| Safer, transfer to Mallory | 60 | 40 | rejected, unknown account |

**Threat model**

| Item | Description |
|---|---|
| Attacker | someone who resends or edits a payment request |
| Asset | account balances |
| Weakness | no nonce and no account check |
| Defence | sender nonce, account validation, and signatures in a real system |

## Terminal output

Output of a test run on Linux. The full text is also in [output.txt](output.txt), and the code is in [solution.py](solution.py).

```text
$ python3 solution.py
UNSAFE ledger after duplicate instruction: {'Alice': 20, 'Bob': 80}
REPLAY REJECTED: nonce rejected
SAFER ledger after duplicate instruction: {'Alice': 60, 'Bob': 40}
UNKNOWN RECIPIENT REJECTED: unknown account rejected
PASS: a nonce stopped accidental/malicious replay in this toy model.
LIMITATION: real security additionally needs signatures, chain IDs, validation and operational controls.
$ python3 -m py_compile solution.py
```

## Kali Linux screenshots

Code and program output:

![Lab 12 Kali screenshot 1](kali_screenshot_1.png)

## Viva

**Q1. Does a nonce prove who sent the request?**

No. It only shows that the request has not been used before. Proving the sender needs a signature.

**Q2. How is replay different from double spending?**

Replay submits the same accepted instruction again. Double spending uses the same funds in two conflicting transactions.

**Q3. Can hashing stop phishing?**

No. Phishing tricks a person into approving something or giving away a key. A hash only detects changed data.

**Q4. Why must a rejected transfer leave balances unchanged?**

If only part of the update were applied, money could vanish or appear. All checks therefore run before any balance is changed.

**Q5. Why is a chain ID useful in real systems?**

It ties a signed transaction to one network, so it cannot be replayed on another network.
