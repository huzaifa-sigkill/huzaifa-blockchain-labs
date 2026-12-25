#!/usr/bin/env python3
"""Week 15 capstone: offline certificate hash ledger with a command-line interface.

LOCAL EDUCATIONAL PROTOTYPE: actor names are NOT cryptographic authentication.
Never input real student names, grades, or credentials.
"""
import argparse, hashlib, json, tempfile
from pathlib import Path

def H(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def blank():return {'issuer':'Demo-Registrar','blocks':[]}
def load(path):
    if not path.exists(): raise ValueError('File not found: run init first')
    return json.loads(path.read_text(encoding='utf-8'))
def save(path,data):path.write_text(json.dumps(data,indent=2),encoding='utf-8')
def add_event(data,event,actor):
    if actor!=data['issuer']:raise ValueError('issuer label not allowed by this toy role policy')
    blocks=data['blocks'];previous=blocks[-1]['hash'] if blocks else '0'*64
    body={'height':len(blocks),'previous_hash':previous,'event':event}
    blocks.append(dict(body,hash=H(body)))
def audit(data):
    prior='0'*64
    for i,b in enumerate(data['blocks']):
        body={k:v for k,v in b.items() if k!='hash'}
        if b['height']!=i or b['previous_hash']!=prior or H(body)!=b['hash']:
            return False,f'bad block at index {i}'
        prior=b['hash']
    return True,'all hashes and links match'
def status(data,cert_id):
    good,msg=audit(data)
    if not good: return 'INVALID LEDGER: '+msg
    matching=[b['event'] for b in data['blocks'] if b['event']['id']==cert_id]
    if not matching:return 'NOT FOUND'
    return 'REVOKED' if matching[-1]['action']=='REVOKE' else 'ISSUED'
def exercise():
    with tempfile.TemporaryDirectory() as temp:
        file=Path(temp)/'demo.json';d=blank()
        add_event(d,{'action':'ISSUE','id':'DEMO-001'},'Demo-Registrar');save(file,d)
        print('ISSUED STATUS:',status(load(file),'DEMO-001'))
        add_event(d,{'action':'REVOKE','id':'DEMO-001'},'Demo-Registrar')
        print('REVOKED STATUS:',status(d,'DEMO-001'))
        d['blocks'][0]['event']['id']='FAKE-999'
        print('AFTER TAMPERING:',audit(d))
        assert not audit(d)[0]
    print('PASS: issue, revoke and tamper detection demonstrated.')

p=argparse.ArgumentParser()
p.add_argument('command',nargs='?',default='demo',choices=['demo','init','issue','revoke','verify','audit'])
p.add_argument('id',nargs='?',help='Demo certificate ID for issue/revoke/verify')
p.add_argument('--file',default='certificate_ledger.json')
p.add_argument('--actor',default='Demo-Registrar')
p.add_argument('--reason',default=None,help='optional fictitious revocation reason')
a=p.parse_args();file=Path(a.file)
if a.command=='demo':exercise()
elif a.command=='init':
    if file.exists():raise SystemExit('Refusing to overwrite existing file')
    save(file,blank());print('Created:',file)
else:
    d=load(file)
    if a.command in ('issue','revoke','verify') and not a.id:raise SystemExit('Please provide certificate ID')
    good,message=audit(d)
    if not good:raise SystemExit('File failed audit: '+message)
    if a.command=='audit':print('AUDIT:',message)
    elif a.command=='verify':print('CERTIFICATE:',a.id,status(d,a.id))
    else:
        current=status(d,a.id)
        if a.command=='issue' and current!='NOT FOUND':raise SystemExit('ID already in use')
        if a.command=='revoke' and current!='ISSUED':raise SystemExit('Only issued IDs can be revoked')
        event={'action':a.command.upper(),'id':a.id}
        if a.command=='revoke' and a.reason is not None:
            event['reason']=a.reason
        add_event(d,event,a.actor)
        save(file,d);print('Recorded',a.command.upper(),a.id,('reason='+a.reason if a.command=='revoke' and a.reason else ''))
