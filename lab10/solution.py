#!/usr/bin/env python3
"""Week 10: enforce escrow transitions with deterministic rules (toy contract)."""
from dataclasses import dataclass
@dataclass
class Escrow:
    buyer:str='Alice'
    seller:str='Bob'
    price:int=150
    state:str='CREATED'
    escrowed:int=0
    def deposit(self,actor,amount):
        if self.state!='CREATED' or actor!=self.buyer or amount!=self.price:
            raise ValueError('Only buyer may deposit exact price before funding')
        self.escrowed=amount;self.state='FUNDED'
    def release(self,actor,delivered):
        if self.state!='FUNDED' or actor!=self.buyer or not delivered:
            raise ValueError('Release needs funded contract, buyer approval and delivery')
        self.state='RELEASED';return self.escrowed
    def refund(self,buyer_actor,seller_actor):
        if self.state!='FUNDED' or buyer_actor!=self.buyer or seller_actor!=self.seller:
            raise ValueError('Refund requires FUNDED state and both parties consent')
        amount=self.escrowed
        self.escrowed=0
        self.state='REFUNDED'
        return amount
    def cancel(self,actor):
        if self.state!='CREATED' or actor!=self.buyer:
            raise ValueError('Only buyer can cancel before funding')
        self.state='CANCELLED'
e=Escrow()
for title,fn in [('Early release',lambda:e.release('Alice',True)),
                 ('Seller tries to fund',lambda:e.deposit('Bob',150))]:
    try:fn()
    except ValueError as err:print('REJECTED',title,':',err)
e.deposit('Alice',150);print('AFTER DEPOSIT:',e)
try:e.release('Alice',False)
except ValueError as err:print('REJECTED without delivery:',err)
paid=e.release('Alice',True)
print('AFTER RELEASE:',e,'paid=',paid)
try:e.release('Alice',True)
except ValueError as err:print('REJECTED replay:',err)
assert paid==150 and e.state=='RELEASED'
refund_case=Escrow()
refund_case.deposit('Alice',150)
try:refund_case.refund('Alice','Eve')
except ValueError as err:print('REJECTED unilateral refund:',err)
refund_amount=refund_case.refund('Alice','Bob')
print('AFTER MUTUALLY AGREED REFUND:',refund_case,'refunded=',refund_amount)
assert refund_amount==150 and refund_case.state=='REFUNDED' and refund_case.escrowed==0
try:refund_case.refund('Alice','Bob')
except ValueError as err:print('REJECTED repeat refund:',err)
print('PASS: state transitions and authorization checks enforced.')
print('NOTE: no real blockchain, funds, oracle, EVM or Solidity is involved.')
