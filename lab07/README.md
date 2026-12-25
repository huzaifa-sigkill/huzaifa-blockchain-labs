# Lab 07: Public, Private and Consortium Permissions

**Name:** Huzaifa Arif  
**Registration No:** 132251129  
**Course:** Introduction to Blockchain

## Summary

Each network type has a table of who may read, submit and approve. The program sends the same seven requests to each network and prints ALLOW or DENY.

**Extension:** An Auditor role was added to all three networks with read permission only.

## Commands

```bash
python3 solution.py --network public
python3 solution.py --network private
python3 solution.py --network consortium
```

## Results

| Request | Public | Private | Consortium |
|---|---|---|---|
| Alice submit | ALLOW | DENY | DENY |
| Bob approve | DENY | DENY | DENY |
| Registrar submit | ALLOW | ALLOW | ALLOW |
| Employer approve | DENY | DENY | ALLOW |
| Auditor read | ALLOW | ALLOW | ALLOW |
| Auditor submit | DENY | DENY | DENY |
| Auditor approve | DENY | DENY | DENY |

**Membership policy:** a new member joins only after two existing administrators approve, the identity is verified, and the decision is written to the audit log.

## Terminal output

Output of a test run on Linux. The full text is also in [output.txt](output.txt), and the code is in [solution.py](solution.py).

```text
$ python3 solution.py --network public
network=public     actor=Alice      action=submit  -> ALLOW
network=public     actor=Bob        action=approve -> DENY
network=public     actor=Registrar  action=submit  -> ALLOW
network=public     actor=Employer   action=approve -> DENY
network=public     actor=Auditor    action=read    -> ALLOW
network=public     actor=Auditor    action=submit  -> DENY
network=public     actor=Auditor    action=approve -> DENY
PASS: explicit identity, roles and permission checks illustrated.
NOTE: open membership, transaction visibility and actual validator governance are separate questions.
$ python3 solution.py --network private
network=private    actor=Alice      action=submit  -> DENY
network=private    actor=Bob        action=approve -> DENY
network=private    actor=Registrar  action=submit  -> ALLOW
network=private    actor=Employer   action=approve -> DENY
network=private    actor=Auditor    action=read    -> ALLOW
network=private    actor=Auditor    action=submit  -> DENY
network=private    actor=Auditor    action=approve -> DENY
PASS: explicit identity, roles and permission checks illustrated.
NOTE: open membership, transaction visibility and actual validator governance are separate questions.
$ python3 solution.py --network consortium
network=consortium actor=Alice      action=submit  -> DENY
network=consortium actor=Bob        action=approve -> DENY
network=consortium actor=Registrar  action=submit  -> ALLOW
network=consortium actor=Employer   action=approve -> ALLOW
network=consortium actor=Auditor    action=read    -> ALLOW
network=consortium actor=Auditor    action=submit  -> DENY
network=consortium actor=Auditor    action=approve -> DENY
PASS: explicit identity, roles and permission checks illustrated.
NOTE: open membership, transaction visibility and actual validator governance are separate questions.
```

## Kali Linux screenshots

Creating `solution.py` and the first runs:

![Lab 07 Kali screenshot 1](kali_screenshot_1.png)

Complete output for all three networks:

![Lab 07 Kali screenshot 2](kali_screenshot_2.png)

## Viva

**Q1. Can anyone write anything on a public chain?**

No. Anyone can send a transaction, but it is recorded only if it is valid, pays the required fee and is included through consensus.

**Q2. Is it still a consortium if one company controls it?**

Not in a meaningful sense. A consortium shares control among several institutions. With one controller it works as a private network.

**Q3. Why must identities be secured?**

The script believes any name it is given. In a real system, someone could claim to be the Registrar, so each role must be tied to a verified account or key.

**Q4. Why does the Auditor only get read access?**

An auditor has to inspect records without being able to alter them. This is the principle of least privilege.

**Q5. What happens to an actor who is not in the table?**

The lookup returns an empty set, so every action is denied by default.
