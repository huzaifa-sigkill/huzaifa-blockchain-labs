# Lab 14: Off-Chain Credential Verification

**Name:** Huzaifa Arif  
**Registration No:** 132251129  
**Course:** Introduction to Blockchain

## Summary

A sample certificate is kept off the ledger, and only a hash of it with a random nonce is stored. A verifier recalculates the hash and checks whether the certificate was revoked.

**Extension:** An `issue_date` field was added before the hash is made, so changing the date is also detected.

## Commands

```bash
python3 solution.py
python3 -m py_compile solution.py
```

## Results

| Case | Valid? |
|---|---|
| Original certificate | True |
| Grade changed to Distinction | False |
| Date changed to 2026-11-09 | False |
| Original after revocation | False |

## Terminal output

Output of a test run on Linux. The full text is also in [output.txt](output.txt), and the code is in [solution.py](solution.py).

```text
$ python3 solution.py
ON-LEDGER (demo): {'DEMO-001': {'commitment': 'dd4f77265f84bba459be434769ea10a88be7e752e31d5701b649db759699f551', 'revoked': False, 'issuer': 'College-A'}}
OFF-LEDGER: credential content kept separate
VALID original? True
VALID forged? False
VALID date-forged? False
VALID after revocation? False
PASS: integrity check and revocation state demonstrated.
CAUTION: issuer authorization, real signatures, privacy and governance require separate design.
$ python3 -m py_compile solution.py
```

## Kali Linux screenshots

Entering the `solution.py` code in the Kali terminal:

![Lab 14 Kali screenshot 1](kali_screenshot_1.png)

## Viva

**Q1. Does a matching commitment prove who issued the certificate?**

No. It proves that the content matches what was stored. The issuer has to be authenticated separately, for example by a signature.

**Q2. Should grades be stored publicly on a chain?**

Generally no. They are private and a public chain cannot easily remove them. It is better to store a commitment and keep the record under access control.

**Q3. What does a fair revocation process need?**

A clear authority, a recorded time and reason, evidence, a way to correct mistakes and a way to appeal.

**Q4. Why is a random nonce included?**

Certificate fields are easy to guess. The nonce stops someone from testing guesses against the stored hash, provided the nonce is not published.

**Q5. Why does the commitment change on every run?**

A new nonce is generated each time. The True and False results stay the same.
