# Lab 06: Stake-Weighted Validator Selection

**Name:** Huzaifa Arif  
**Registration No:** 132251129  
**Course:** Introduction to Blockchain

## Summary

Four validators are drawn at random, with a chance proportional to their stake. The observed share of wins is compared with the expected share, first normally and then after a penalty on Amina.

**Extension:** A fourth validator, Dalia, was added with a stake of 10, which makes the total 110.

## Commands

```bash
python3 solution.py
python3 solution.py --rounds 10000
python3 solution.py --slash
```

## Results

| Validator | Stake | Expected | Stake after slashing | Expected after slashing |
|---|---|---|---|---|
| Amina | 50 | 45.5% | 30 | 33.3% |
| Bilal | 30 | 27.3% | 30 | 33.3% |
| Chen | 20 | 18.2% | 20 | 22.2% |
| Dalia | 10 | 9.1% | 10 | 11.1% |
| Total | 110 | 100% | 90 | 100% |

## Terminal output

Output of a test run on Linux. The full text is also in [output.txt](output.txt), and the code is in [solution.py](solution.py).

```text
$ python3 solution.py
Amina  stake= 50 expected= 45.5% observed= 45.6%
Bilal  stake= 30 expected= 27.3% observed= 28.4%
Chen   stake= 20 expected= 18.2% observed= 16.2%
Dalia  stake= 10 expected=  9.1% observed=  9.8%
EXPECTED SHARE SUM: 110 stake units
PASS: stake-weighted selection and optional penalty modeled.
CAUTION: validator selection in real chains depends on protocol and many additional checks.
$ python3 solution.py --rounds 10000
Amina  stake= 50 expected= 45.5% observed= 46.5%
Bilal  stake= 30 expected= 27.3% observed= 27.2%
Chen   stake= 20 expected= 18.2% observed= 17.5%
Dalia  stake= 10 expected=  9.1% observed=  8.9%
EXPECTED SHARE SUM: 110 stake units
PASS: stake-weighted selection and optional penalty modeled.
CAUTION: validator selection in real chains depends on protocol and many additional checks.
$ python3 solution.py --slash
DEMO: validator Amina violated toy rules: 20 units slashed
Amina  stake= 30 expected= 33.3% observed= 32.8%
Bilal  stake= 30 expected= 33.3% observed= 35.5%
Chen   stake= 20 expected= 22.2% observed= 20.3%
Dalia  stake= 10 expected= 11.1% observed= 11.4%
EXPECTED SHARE SUM: 90 stake units
PASS: stake-weighted selection and optional penalty modeled.
CAUTION: validator selection in real chains depends on protocol and many additional checks.
```

## Kali Linux screenshots

Creating `solution.py` and the first runs:

![Lab 06 code and first runs on Kali](kali_screenshot_1.png)

All three runs, including `--slash`:

![Lab 06 complete output on Kali](kali_screenshot_2.png)

## Viva

**Q1. What do validators do besides being selected?**

They check that blocks and transactions follow the rules, vote on (attest to) blocks, and help the chain reach finality.

**Q2. Can a large stake make an invalid transaction acceptable?**

No. Stake affects how often a validator is chosen. Other validators still reject a block that breaks the rules, and the proposer may be penalised.

**Q3. How is Ethereum proof of stake different from this script?**

Ethereum uses time slots, committees, attestations, finality checkpoints and defined slashing conditions. This script is only a weighted random draw.

**Q4. Why are 10,000 rounds usually closer to the expected values than 2,000?**

Random variation averages out as the sample grows, so observed shares tend to approach the true probabilities.

**Q5. Why is the fixed seed 2026 not suitable for a real network?**

Anyone who knows the seed can work out every future winner. A real protocol needs randomness that participants cannot predict or control.
