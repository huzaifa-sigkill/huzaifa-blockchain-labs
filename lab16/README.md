# Lab 16: Project Quality Report with Five Checks

**Name:** Huzaifa Arif  
**Registration No:** 132251129  
**Course:** Introduction to Blockchain

## Summary

This script runs the Lab 15 project automatically, checks its output and writes a JSON report. It also lists what a person still has to review.

**Extension:** A fifth check creates an empty ledger and confirms that an unknown certificate returns NOT FOUND.

## Commands

```bash
python3 solution.py --project ../lab15/solution.py
cat week16_quality_report.json
python3 solution.py --project ../lab15/solution.py --report final_quality.json
python3 -m json.tool final_quality.json | head -n 65
```

## Results

| Check | Expected evidence | Result |
|---|---|---|
| built-in demo | PASS | PASS |
| issuer decision | ISSUED | PASS |
| revocation | REVOKED | PASS |
| tamper detection | audit returns False | PASS |
| unknown certificate (new) | NOT FOUND | PASS |

## Terminal output

Output of a test run on Linux. The full text is also in [output.txt](output.txt), and the code is in [solution.py](solution.py).

```text
$ python3 solution.py --project ../lab15/solution.py
PASS: built-in demo
PASS: issuer decision
PASS: revocation
PASS: tamper detection
PASS: unknown certificate
REPORT: week16_quality_report.json
AUTOMATED PASS RATE: 5 / 5
PASS: educational project checks passed; manual rubric review still required.
$ cat week16_quality_report.json
{
  "project": "../lab15/solution.py",
  "automated_checks": [
    {
      "check": "built-in demo",
      "passed": true,
      "evidence": "PASS:"
    },
    {
      "check": "issuer decision",
      "passed": true,
      "evidence": "ISSUED STATUS: ISSUED"
    },
    {
      "check": "revocation",
      "passed": true,
      "evidence": "REVOKED STATUS: REVOKED"
    },
    {
      "check": "tamper detection",
      "passed": true,
      "evidence": "AFTER TAMPERING: (False,"
    },
    {
      "check": "unknown certificate",
      "passed": true,
      "evidence": "NOT FOUND"
    }
  ],
  "manual_review_required": [
    "real identity verification",
    "privacy",
    "stakeholder requirements",
    "design justification",
    "accessibility"
  ]
}
$ python3 solution.py --project ../lab15/solution.py --report final_quality.json
PASS: built-in demo
PASS: issuer decision
PASS: revocation
PASS: tamper detection
PASS: unknown certificate
REPORT: final_quality.json
AUTOMATED PASS RATE: 5 / 5
PASS: educational project checks passed; manual rubric review still required.
$ python3 -m json.tool final_quality.json | head -n 65
{
    "project": "../lab15/solution.py",
    "automated_checks": [
        {
            "check": "built-in demo",
            "passed": true,
            "evidence": "PASS:"
        },
        {
            "check": "issuer decision",
            "passed": true,
            "evidence": "ISSUED STATUS: ISSUED"
        },
        {
            "check": "revocation",
            "passed": true,
            "evidence": "REVOKED STATUS: REVOKED"
        },
        {
            "check": "tamper detection",
            "passed": true,
            "evidence": "AFTER TAMPERING: (False,"
        },
        {
            "check": "unknown certificate",
            "passed": true,
            "evidence": "NOT FOUND"
        }
    ],
    "manual_review_required": [
        "real identity verification",
        "privacy",
        "stakeholder requirements",
        "design justification",
        "accessibility"
    ]
}
```

## Kali Linux screenshots

Entering the `solution.py` code in the Kali terminal:

![Lab 16 Kali screenshot 1](kali_screenshot_1.png)

## Viva

**Q1. What do the automatic checks cover least?**

Governance, identity checking, privacy and the needs of real users. These require human review.

**Q2. How can we show that the project is not ready for production?**

Roles are plain text, the ledger is one editable JSON file, and there are no signatures, no independent validators and no backup or recovery plan.

**Q3. When is a blockchain justified over a database?**

When several independent organisations must share records and none of them is trusted to run the system alone, and the benefit is worth the extra cost.

**Q4. Why test an unknown certificate?**

A verifier must not treat a missing record as valid. This checks the failure case.

**Q5. Why save the report as JSON?**

Other tools can read it, and it keeps the evidence for each check in a fixed structure.
