#!/usr/bin/env python3
"""Week 14: verify demo credentials through commitments and revocations."""
import hashlib, json, secrets

def commitment(credential,nonce):
    canonical=json.dumps(credential,sort_keys=True,separators=(',',':')).encode()
    return hashlib.sha256(nonce.encode()+b'|'+canonical).hexdigest()
credential={'certificate_id':'DEMO-001','course':'Introduction to Blockchain','grade':'Pass','issue_date':'2026-11-08'}
nonce=secrets.token_hex(16)
ledger={'DEMO-001':{'commitment':commitment(credential,nonce),'revoked':False,'issuer':'College-A'}}
def verify(record,nonce):
    entry=ledger.get(record.get('certificate_id'))
    return bool(entry and not entry['revoked'] and entry['commitment']==commitment(record,nonce))
print('ON-LEDGER (demo):',ledger)
print('OFF-LEDGER: credential content kept separate')
print('VALID original?',verify(credential,nonce))
forged=dict(credential,grade='Distinction')
print('VALID forged?',verify(forged,nonce))
changed_date=dict(credential,issue_date='2026-11-09')
print('VALID date-forged?',verify(changed_date,nonce))
assert not verify(changed_date,nonce)
ledger['DEMO-001']['revoked']=True
print('VALID after revocation?',verify(credential,nonce))
assert not verify(credential,nonce)
print('PASS: integrity check and revocation state demonstrated.')
print('CAUTION: issuer authorization, real signatures, privacy and governance require separate design.')
