# Lab 10: Escrow Contract as a State Machine

**Name:** Huzaifa Arif  
**Registration No:** 132251129  
**Course:** Introduction to Blockchain

## Summary

An escrow object holds 150 units between a buyer (Alice) and a seller (Bob). Each action is allowed only in the right state and by the right person.

**Extension:** A `refund` method was added. It works only when the contract is FUNDED and both the buyer and the seller are named, and it pays once.

## Commands

```bash
python3 solution.py
python3 -m py_compile solution.py
```

## Results

```mermaid
stateDiagram-v2
  [*] --> CREATED
  CREATED --> FUNDED: buyer deposits 150
  CREATED --> CANCELLED: buyer cancels
  FUNDED --> RELEASED: buyer approves and goods delivered
  FUNDED --> REFUNDED: buyer and seller agree
```

| Action | Result |
|---|---|
| Release before funding | Rejected |
| Seller tries to deposit | Rejected |
| Release without delivery | Rejected |
| Release after delivery | 150 paid, RELEASED |
| Second release | Rejected |
| Refund with Eve instead of Bob | Rejected |
| Refund with Alice and Bob | 150 returned, REFUNDED |
| Second refund | Rejected |

## Terminal output

Output of a test run on Linux. The full text is also in [output.txt](output.txt), and the code is in [solution.py](solution.py).

```text
$ python3 solution.py
REJECTED Early release : Release needs funded contract, buyer approval and delivery
REJECTED Seller tries to fund : Only buyer may deposit exact price before funding
AFTER DEPOSIT: Escrow(buyer='Alice', seller='Bob', price=150, state='FUNDED', escrowed=150)
REJECTED without delivery: Release needs funded contract, buyer approval and delivery
AFTER RELEASE: Escrow(buyer='Alice', seller='Bob', price=150, state='RELEASED', escrowed=150) paid= 150
REJECTED replay: Release needs funded contract, buyer approval and delivery
REJECTED unilateral refund: Refund requires FUNDED state and both parties consent
AFTER MUTUALLY AGREED REFUND: Escrow(buyer='Alice', seller='Bob', price=150, state='REFUNDED', escrowed=0) refunded= 150
REJECTED repeat refund: Refund requires FUNDED state and both parties consent
PASS: state transitions and authorization checks enforced.
NOTE: no real blockchain, funds, oracle, EVM or Solidity is involved.
$ python3 -m py_compile solution.py
```

## Kali Linux screenshots

Creating `solution.py`:

![Lab 10 Kali screenshot 1](kali_screenshot_1.png)

Program output:

![Lab 10 Kali screenshot 2](kali_screenshot_2.png)

## Viva

**Q1. What would be different on a real blockchain?**

Many nodes would run the contract and agree on the result. Callers would sign transactions and pay gas, and the state would be stored on the chain.

**Q2. Who confirms that the goods were delivered?**

The contract cannot see the outside world. It needs a trusted oracle or a dispute process. Here, delivery is just a value passed to the function.

**Q3. Why are bugs in deployed contracts serious?**

The code may already control money, and deployed code is hard to change. An upgrade needs a planned mechanism and carries its own risk.

**Q4. How is a double refund prevented?**

The first refund changes the state to REFUNDED and sets the held amount to zero. The next call fails because the state is no longer FUNDED.

**Q5. Is naming both parties real consent?**

No, they are only text values. A real contract would require a signature from each party.
