# Lab 15: Certificate Ledger Command-Line Project

**Name:** Huzaifa Arif  
**Registration No:** 132251129  
**Course:** Introduction to Blockchain

## Summary

A small command-line tool stores certificate events in a JSON file. Every block contains the hash of the block before it, and `audit` recalculates the whole chain.

**Extension:** `revoke` accepts a `--reason`. The reason is saved inside the event, so it is covered by the block hash.

## Commands

```bash
rm -f class_ledger.json
python3 solution.py demo
python3 solution.py init --file class_ledger.json
python3 solution.py issue DEMO-101 --file class_ledger.json
python3 solution.py verify DEMO-101 --file class_ledger.json
python3 solution.py revoke DEMO-101 --reason "Sample administrative correction" --file class_ledger.json
python3 solution.py verify DEMO-101 --file class_ledger.json
python3 solution.py audit --file class_ledger.json
python3 -m json.tool class_ledger.json | head -n 45
```

## Results

| Step | Result |
|---|---|
| init | file created |
| issue DEMO-101 | ISSUE recorded |
| verify | ISSUED |
| revoke with reason | REVOKE recorded |
| verify | REVOKED |
| audit | all hashes and links match |
| demo, first block edited | detected: bad block at index 0 |

## Terminal output

Output of a test run on Linux. The full text is also in [output.txt](output.txt), and the code is in [solution.py](solution.py).

```text
$ rm -f class_ledger.json
$ python3 solution.py demo
ISSUED STATUS: ISSUED
REVOKED STATUS: REVOKED
AFTER TAMPERING: (False, 'bad block at index 0')
PASS: issue, revoke and tamper detection demonstrated.
$ python3 solution.py init --file class_ledger.json
Created: class_ledger.json
$ python3 solution.py issue DEMO-101 --file class_ledger.json
Recorded ISSUE DEMO-101 
$ python3 solution.py verify DEMO-101 --file class_ledger.json
CERTIFICATE: DEMO-101 ISSUED
$ python3 solution.py revoke DEMO-101 --reason "Sample administrative correction" --file class_ledger.json
Recorded REVOKE DEMO-101 reason=Sample administrative correction
$ python3 solution.py verify DEMO-101 --file class_ledger.json
CERTIFICATE: DEMO-101 REVOKED
$ python3 solution.py audit --file class_ledger.json
AUDIT: all hashes and links match
$ python3 -m json.tool class_ledger.json | head -n 45
{
    "issuer": "Demo-Registrar",
    "blocks": [
        {
            "height": 0,
            "previous_hash": "0000000000000000000000000000000000000000000000000000000000000000",
            "event": {
                "action": "ISSUE",
                "id": "DEMO-101"
            },
            "hash": "df1166b0413b864169eef88bdf8d0c991538f984046a1e5d737cf37acb5e1573"
        },
        {
            "height": 1,
            "previous_hash": "df1166b0413b864169eef88bdf8d0c991538f984046a1e5d737cf37acb5e1573",
            "event": {
                "action": "REVOKE",
                "id": "DEMO-101",
                "reason": "Sample administrative correction"
            },
            "hash": "b0f540254232fdca04863880dea56a1029dd6749503bd94e8e5ffb227983de38"
        }
    ]
}
```

## Kali Linux screenshots

All ledger commands and the saved JSON file:

![Lab 15 Kali screenshot 1](kali_screenshot_1.png)

## Viva

**Q1. Could the owner of the file rewrite the history?**

Yes. They could edit the events and recalculate every hash. Signatures, outside copies or several independent validators are needed to expose that.

**Q2. Why is a role name not authentication?**

Anyone can type the same name. Authentication needs proof, such as a signature made with a private key.

**Q3. When is a signed database log a better choice?**

When one trusted organisation already manages the records. It is simpler and cheaper, and there is no group of separate parties that needs consensus.

**Q4. Why is a certificate revoked instead of deleted?**

Deleting would remove history and break the chain. A revoke event keeps the record of what happened and why.

**Q5. Why does init refuse an existing file?**

To avoid wiping a ledger by accident.
