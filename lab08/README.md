# Lab 08: Six Unit Tests for a Hash Chain

**Name:** Huzaifa Arif  
**Registration No:** 132251129  
**Course:** Introduction to Blockchain

## Summary

A three-block chain (genesis, issue, revoke) is tested with Python unittest. The tests confirm that a correct chain passes and that damaged chains are refused.

**Extension:** Two tests were added: `test_chain_length` and `test_genesis_previous_hash`. This brings the total to six.

## Commands

```bash
python3 solution.py
python3 solution.py ReviewTests.test_tamper_rejected
python3 solution.py ReviewTests.test_chain_length
python3 -m py_compile solution.py
```

## Results

| Test | What it checks | Result |
|---|---|---|
| test_valid_chain | an untouched chain is accepted | ok |
| test_tamper_rejected | edited event is refused | ok |
| test_broken_link_rejected | wrong previous hash is refused | ok |
| test_hash_is_repeatable | same input gives same hash | ok |
| test_chain_length (new) | chain has 3 blocks | ok |
| test_genesis_previous_hash (new) | genesis points to 64 zeros | ok |

## Terminal output

Output of a test run on Linux. The full text is also in [output.txt](output.txt), and the code is in [solution.py](solution.py).

```text
$ python3 solution.py
test_broken_link_rejected (__main__.ReviewTests.test_broken_link_rejected) ... ok
test_chain_length (__main__.ReviewTests.test_chain_length) ... ok
test_genesis_previous_hash (__main__.ReviewTests.test_genesis_previous_hash) ... ok
test_hash_is_repeatable (__main__.ReviewTests.test_hash_is_repeatable) ... ok
test_tamper_rejected (__main__.ReviewTests.test_tamper_rejected) ... ok
test_valid_chain (__main__.ReviewTests.test_valid_chain) ... ok

----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
$ python3 solution.py ReviewTests.test_tamper_rejected
test_tamper_rejected (__main__.ReviewTests.test_tamper_rejected) ... ok

----------------------------------------------------------------------
Ran 1 test in 0.000s

OK
$ python3 solution.py ReviewTests.test_chain_length
test_chain_length (__main__.ReviewTests.test_chain_length) ... ok

----------------------------------------------------------------------
Ran 1 test in 0.000s

OK
$ python3 -m py_compile solution.py
```

## Kali Linux screenshots

Creating `solution.py` with the six tests:

![Lab 08 Kali screenshot 1](kali_screenshot_1.png)

Test results:

![Lab 08 Kali screenshot 2](kali_screenshot_2.png)

## Viva

**Q1. Why include tests that use bad data?**

A checker that accepts everything would pass a test with good data only. Bad data shows that it really refuses a damaged chain.

**Q2. Do six passing tests prove consensus?**

No. They run on one computer and do not cover other nodes, network delay or dishonest participants.

**Q3. Which earlier labs does this build on?**

Labs 2 and 3 for blocks and hashes, Lab 4 for how messages spread between nodes, and Lab 7 for permission models.

**Q4. What does py_compile tell us?**

Only that the syntax is valid. It prints nothing on success and does not run any test.

**Q5. Why must hashing be repeatable?**

Every node has to get the same hash for the same block, otherwise they could never agree that a chain is valid.
