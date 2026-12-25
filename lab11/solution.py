#!/usr/bin/env python3
"""Week 11: compare simplified Bitcoin-like UTXO and Ethereum-like accounts."""
from dataclasses import dataclass
@dataclass(frozen=True)
class UTXO:
    id:str
    owner:str
    value:int
utxos={'genesis:0':UTXO('genesis:0','Alice',1000)}
def spend(input_id,receiver,amount,fee):
    if input_id not in utxos:raise ValueError('input already spent or not found')
    selected=utxos[input_id]
    change=selected.value-amount-fee
    if amount<=0 or fee<0 or change<0:raise ValueError('insufficient input value')
    del utxos[input_id]
    utxos['tx1:0']=UTXO('tx1:0',receiver,amount)
    if change:utxos['tx1:1']=UTXO('tx1:1',selected.owner,change)
    return change
print('BITCOIN-LIKE: source UTXO = 1000 units; extended amount=700 fee=50')
change=spend('genesis:0','Bob',700,50)
print('Outputs:',utxos,'fee=50 change=',change)
try:spend('genesis:0','Eve',600,0)
except ValueError as error:print('REJECTED DOUBLE-SPEND:',error)
accounts={'Alice':{'balance':1000,'nonce':0},'Bob':{'balance':0,'nonce':0}}
def transfer(sender,receiver,amount,fee,nonce):
    a=accounts[sender]
    if nonce!=a['nonce']:raise ValueError('wrong nonce or replay')
    if amount+fee>a['balance']:raise ValueError('not enough balance for amount plus fee')
    a['balance']-=amount+fee;a['nonce']+=1;accounts[receiver]['balance']+=amount
print('ETHEREUM-LIKE: account balances before:',accounts)
transfer('Alice','Bob',700,10,0)
print('Balances after:',accounts,'(10-unit illustrative fee)')
try:transfer('Alice','Bob',10,1,0)
except ValueError as error:print('REJECTED ACCOUNT REPLAY:',error)
assert change==250 and accounts['Alice']['balance']==290 and accounts['Bob']['balance']==700
print('PASS: UTXO ownership, account nonce and toy fees demonstrated.')
print('WARNING: units, actual Ethereum gas calculation and signatures are simplified.')
