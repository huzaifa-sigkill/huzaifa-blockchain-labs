#!/usr/bin/env python3
"""Week 12: safely demonstrate transaction replay in an OFFLINE local toy."""
class BadLedger:
    def __init__(self):self.balances={'Alice':100,'Bob':0}
    def transfer(self,sender,recipient,amount):
        if self.balances[sender]<amount:raise ValueError('insufficient')
        self.balances[sender]-=amount;self.balances[recipient]+=amount
class SaferLedger:
    def __init__(self):
        self.balances={'Alice':100,'Bob':0};self.next_nonce={'Alice':0,'Bob':0}
    def transfer(self,sender,recipient,amount,nonce):
        if sender not in self.balances or recipient not in self.balances:
            raise ValueError('unknown account rejected')
        if amount<=0:raise ValueError('invalid amount')
        if nonce != self.next_nonce[sender]:raise ValueError('nonce rejected')
        if self.balances[sender]<amount:raise ValueError('insufficient')
        self.balances[sender]-=amount;self.balances[recipient]+=amount
        self.next_nonce[sender]+=1
bad=BadLedger();bad.transfer('Alice','Bob',40);bad.transfer('Alice','Bob',40)
print('UNSAFE ledger after duplicate instruction:',bad.balances)
good=SaferLedger();good.transfer('Alice','Bob',40,nonce=0)
try:good.transfer('Alice','Bob',40,nonce=0)
except ValueError as err:print('REPLAY REJECTED:',err)
print('SAFER ledger after duplicate instruction:',good.balances)
try:good.transfer('Alice','Mallory',5,nonce=1)
except ValueError as err:print('UNKNOWN RECIPIENT REJECTED:',err)
else:raise AssertionError('Unknown account was accepted')
assert good.balances=={'Alice':60,'Bob':40}
assert good.balances['Alice']==60 and bad.balances['Alice']==20
print('PASS: a nonce stopped accidental/malicious replay in this toy model.')
print('LIMITATION: real security additionally needs signatures, chain IDs, validation and operational controls.')
