# Labs 5 to 16: Kali commands (Huzaifa Arif)

Har lab mein pehle Step 1 ka poora block paste karein (solution.py ban jati hai), phir Step 2 chalayein aur screenshot lein. Lab 16 se pehle Lab 15 karna zaroori hai.

## Lab 5: Proof-of-Work Search with Three Different Headers

**Step 1**
```bash
mkdir -p ~/blockchain-labs/lab05 && cd ~/blockchain-labs/lab05
cat > solution.py << 'EOF'
#!/usr/bin/env python3
"""Week 05: small local PoW puzzle. Never mine cryptocurrency here."""
import argparse, hashlib, json, time

def mine(data, difficulty):
    nonce = 0; start = time.perf_counter()
    while True:
        raw = json.dumps(dict(data, nonce=nonce), sort_keys=True).encode()
        h = hashlib.sha256(raw).hexdigest()
        if h.startswith('0' * difficulty):
            return nonce, h, nonce + 1, time.perf_counter() - start
        nonce += 1

p = argparse.ArgumentParser()
p.add_argument('--difficulty', type=int, default=3, choices=[1, 2, 3, 4])
p.add_argument('--data', default='issue certificate C-001', help='vary header data for repeated experiments')
args = p.parse_args()
header = {'height': 7, 'previous_hash': 'abc123', 'data': args.data}
nonce, h, tries, elapsed = mine(header, args.difficulty)
print('BLOCK HEADER DATA:', args.data)
print(f'difficulty={args.difficulty} nonce={nonce} attempts={tries} elapsed={elapsed:.3f}s')
print('VALID HASH:', h)
changed = dict(header, data='issue certificate C-999')
new_hash = hashlib.sha256(json.dumps(dict(changed, nonce=nonce), sort_keys=True).encode()).hexdigest()
print('CHANGED DATA WITH OLD NONCE:', new_hash)
assert h.startswith('0' * args.difficulty)
print('PASS: a valid nonce was found; changing data invalidates old block hash.')
print('CAUTION: this is a tiny PoW analogy, not Bitcoin security.')
EOF
```

**Step 2**
```bash
python3 solution.py --difficulty 1
python3 solution.py --difficulty 2
python3 solution.py --difficulty 3 --data "issue certificate C-010"
python3 solution.py --difficulty 3 --data "issue certificate C-011"
python3 solution.py --difficulty 3 --data "issue certificate C-012"
python3 solution.py --difficulty 4
```

## Lab 6: Stake-Weighted Validator Selection

**Step 1**
```bash
mkdir -p ~/blockchain-labs/lab06 && cd ~/blockchain-labs/lab06
cat > solution.py << 'EOF'
#!/usr/bin/env python3
"""Week 06: seeded weighted draw; deliberately NOT a production PoS protocol."""
import argparse, collections, random

p = argparse.ArgumentParser()
p.add_argument('--rounds', type=int, default=2000)
p.add_argument('--slash', action='store_true')
args = p.parse_args()
assert 1 <= args.rounds <= 100000
stake = {'Amina': 50, 'Bilal': 30, 'Chen': 20, 'Dalia': 10}
if args.slash:
    print('DEMO: validator Amina violated toy rules: 20 units slashed')
    stake['Amina'] -= 20
rng = random.Random(2026)
choices = rng.choices(list(stake), weights=list(stake.values()), k=args.rounds)
counts = collections.Counter(choices)
for name, amount in stake.items():
    print(f'{name:6} stake={amount:3} expected={amount/sum(stake.values()):6.1%} observed={counts[name]/args.rounds:6.1%}')
assert sum(counts.values()) == args.rounds
print('EXPECTED SHARE SUM:', sum(stake.values()), 'stake units')
print('PASS: stake-weighted selection and optional penalty modeled.')
print('CAUTION: validator selection in real chains depends on protocol and many additional checks.')
EOF
```

**Step 2**
```bash
python3 solution.py
python3 solution.py --rounds 10000
python3 solution.py --slash
```

## Lab 7: Public, Private and Consortium Permissions

**Step 1**
```bash
mkdir -p ~/blockchain-labs/lab07 && cd ~/blockchain-labs/lab07
cat > solution.py << 'EOF'
#!/usr/bin/env python3
"""Week 07: role-based governance experiment, not a live blockchain."""
import argparse
POLICIES={
 'public':{'Alice':{'read','submit'},'Bob':{'read','submit'},'Registrar':{'read','submit'},'Auditor':{'read'}},
 'private':{'Alice':set(),'Bob':set(),'Registrar':{'read','submit','approve'},'Auditor':{'read'}},
 'consortium':{'Alice':{'read'},'Bob':{'read'},'Registrar':{'read','submit','approve'},'Employer':{'read','approve'},'Auditor':{'read'}}
}
p=argparse.ArgumentParser();p.add_argument('--network',choices=POLICIES,default='consortium');args=p.parse_args()
policy=POLICIES[args.network]
requests=[('Alice','submit'),('Bob','approve'),('Registrar','submit'),('Employer','approve'),('Auditor','read'),('Auditor','submit'),('Auditor','approve')]
for actor,action in requests:
    allowed=action in policy.get(actor,set())
    print(f'network={args.network:10} actor={actor:10} action={action:7} -> {"ALLOW" if allowed else "DENY"}')
assert all(POLICIES[n]['Auditor']=={'read'} for n in POLICIES)
assert 'approve' in POLICIES['consortium']['Employer']
assert 'approve' not in POLICIES['public']['Alice']
print('PASS: explicit identity, roles and permission checks illustrated.')
print('NOTE: open membership, transaction visibility and actual validator governance are separate questions.')
EOF
```

**Step 2**
```bash
python3 solution.py --network public
python3 solution.py --network private
python3 solution.py --network consortium
```

## Lab 8: Six Unit Tests for a Hash Chain

**Step 1**
```bash
mkdir -p ~/blockchain-labs/lab08 && cd ~/blockchain-labs/lab08
cat > solution.py << 'EOF'
#!/usr/bin/env python3
"""Week 08: integrated blockchain validation using Python's unittest."""
import argparse, hashlib, json, unittest

def hash_block(b):
    return hashlib.sha256(json.dumps(b,sort_keys=True).encode()).hexdigest()
def create_chain():
    blocks=[];previous='0'*64
    for height,text in enumerate(['genesis','issue C-001','revoke C-001']):
        b={'height':height,'previous_hash':previous,'event':text}
        b['hash']=hash_block(b);blocks.append(b);previous=b['hash']
    return blocks
def verify(blocks):
    for i,b in enumerate(blocks):
        if hash_block({k:v for k,v in b.items() if k!='hash'})!=b['hash']:return False
        if i and b['previous_hash']!=blocks[i-1]['hash']:return False
    return True
class ReviewTests(unittest.TestCase):
    def test_valid_chain(self):self.assertTrue(verify(create_chain()))
    def test_tamper_rejected(self):
        chain=create_chain();chain[1]['event']='issue C-999'
        self.assertFalse(verify(chain))
    def test_broken_link_rejected(self):
        chain=create_chain();chain[2]['previous_hash']='fake'
        self.assertFalse(verify(chain))
    def test_chain_length(self):
        self.assertEqual(len(create_chain()),3)
    def test_genesis_previous_hash(self):
        self.assertEqual(create_chain()[0]['previous_hash'],'0'*64)
    def test_hash_is_repeatable(self):
        self.assertEqual(hash_block({'x':1}),hash_block({'x':1}))
if __name__=='__main__':
    unittest.main(verbosity=2)
EOF
```

**Step 2**
```bash
python3 solution.py
python3 solution.py ReviewTests.test_tamper_rejected
python3 solution.py ReviewTests.test_chain_length
python3 -m py_compile solution.py
```

## Lab 9: Digital Signatures with OpenSSL

**Step 1**
```bash
mkdir -p ~/blockchain-labs/lab09 && cd ~/blockchain-labs/lab09
cat > solution.py << 'EOF'
#!/usr/bin/env python3
"""Week 09: generate temporary RSA keys and sign a fake certificate (OpenSSL)."""
import argparse, pathlib, shutil, subprocess, tempfile
p=argparse.ArgumentParser()
p.add_argument('--message',default='University issued certificate C-777',help='fictitious text to sign')
a=p.parse_args()
if not shutil.which('openssl'):
    raise SystemExit('ERROR: install openssl with sudo apt install openssl')
def call(args,quiet=False):
    p=subprocess.run(args,text=True,capture_output=True)
    if p.returncode and not quiet:
        raise RuntimeError(' '.join(args)+': '+p.stderr)
    return p
with tempfile.TemporaryDirectory(prefix='blockchain_week09_') as folder:
    d=pathlib.Path(folder)
    key=d/'private.pem';pub=d/'public.pem';message=d/'message.txt';sig=d/'signature.bin'
    message.write_text(a.message+'\n',encoding='utf-8')
    call(['openssl','genpkey','-algorithm','RSA','-pkeyopt','rsa_keygen_bits:2048','-out',str(key)])
    call(['openssl','pkey','-in',str(key),'-pubout','-out',str(pub)])
    call(['openssl','dgst','-sha256','-sign',str(key),'-out',str(sig),str(message)])
    valid=call(['openssl','dgst','-sha256','-verify',str(pub),'-signature',str(sig),str(message)])
    print('ORIGINAL MESSAGE:',message.read_text().strip())
    print('VALID SIGNATURE:',valid.stdout.strip())
    message.write_text(a.message+' (MODIFIED)\n',encoding='utf-8')
    bad=call(['openssl','dgst','-sha256','-verify',str(pub),'-signature',str(sig),str(message)],quiet=True)
    print('CHANGED MESSAGE VERIFICATION:',bad.stdout.strip() or bad.stderr.strip())
    assert valid.returncode==0 and bad.returncode!=0
print('PASS: a real cryptographic signature verified; editing the message broke it.')
print('Keys were temporary. For real keys, use appropriate key management; NEVER share a private key.')
EOF
```

**Step 2**
```bash
openssl version
python3 solution.py
python3 solution.py --message "College-A issued MOCK-2026-005"
python3 -m py_compile solution.py
```

## Lab 10: Escrow Contract as a State Machine

**Step 1**
```bash
mkdir -p ~/blockchain-labs/lab10 && cd ~/blockchain-labs/lab10
cat > solution.py << 'EOF'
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
EOF
```

**Step 2**
```bash
python3 solution.py
python3 -m py_compile solution.py
```

## Lab 11: UTXO Model and Account Model

**Step 1**
```bash
mkdir -p ~/blockchain-labs/lab11 && cd ~/blockchain-labs/lab11
cat > solution.py << 'EOF'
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
EOF
```

**Step 2**
```bash
python3 solution.py
python3 -m py_compile solution.py
```

## Lab 12: Replay Attack and Defence

**Step 1**
```bash
mkdir -p ~/blockchain-labs/lab12 && cd ~/blockchain-labs/lab12
cat > solution.py << 'EOF'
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
EOF
```

**Step 2**
```bash
python3 solution.py
python3 -m py_compile solution.py
```

## Lab 13: Merkle Benchmark, Storage and Privacy

**Step 1**
```bash
mkdir -p ~/blockchain-labs/lab13 && cd ~/blockchain-labs/lab13
cat > solution.py << 'EOF'
#!/usr/bin/env python3
"""Week 13: local benchmark; numbers are NOT a real blockchain TPS estimate."""
import argparse, csv, hashlib, json, time
H=lambda b:hashlib.sha256(b).digest()
def merkle_root(values):
    row=[H(v.encode()) for v in values]
    while len(row)>1:
        if len(row)%2:row.append(row[-1])
        row=[H(row[i]+row[i+1]) for i in range(0,len(row),2)]
    return row[0].hex()
p=argparse.ArgumentParser();p.add_argument('--items',type=int,default=2000);p.add_argument('--series',action='store_true',help='benchmark four input sizes and export CSV');p.add_argument('--csv',default='merkle_benchmark.csv');args=p.parse_args()
def benchmark(count):
    assert 1<=count<=50000
    records=[json.dumps({'certificate':f'C-{i:06}','issuer':'Institution-A'}) for i in range(count)]
    start=time.perf_counter()
    individual=[H(s.encode()).hex() for s in records]
    individual_elapsed=time.perf_counter()-start
    start=time.perf_counter()
    root=merkle_root(records)
    merkle_elapsed=time.perf_counter()-start
    return {'items':count,'individual_bytes':len(individual)*32,'root_bytes':32,
            'hash_seconds':round(individual_elapsed,6),'merkle_seconds':round(merkle_elapsed,6),'root':root}
if args.series:
    results=[benchmark(n) for n in (100,2000,5000,10000)]
    with open(args.csv,'w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=results[0].keys())
        writer.writeheader();writer.writerows(results)
    for row in results:
        print('ITEMS:',row['items'],'ROOT:',row['root'][:16],'MERKLE_SECONDS:',row['merkle_seconds'])
    print('CSV FOR GRAPH:',args.csv)
    assert all(row['root_bytes']==32 for row in results)
else:
    r=benchmark(args.items)
    print('INPUT RECORDS:',r['items'])
    print(f"individual digests: {r['items']} x 32 raw bytes = {r['individual_bytes']:,} bytes")
    print('one Merkle root: 32 raw bytes')
    print('Merkle root:',r['root'])
    print(f"LOCAL SHA throughput: {r['items']/max(r['hash_seconds'],1e-9):,.0f} records/s")
    print(f"LOCAL Merkle computation: {r['merkle_seconds']:.4f} seconds")
print('PRIVACY: plain SHA-256 of guessable IDs is NOT sufficient anonymization.')
print('PASS: local benchmark, not a real blockchain TPS measurement.')
EOF
```

**Step 2**
```bash
python3 solution.py --items 100
python3 solution.py --items 2000
python3 solution.py --items 10000
python3 solution.py --series --csv my_measurements.csv
head -n 5 my_measurements.csv
```

## Lab 14: Off-Chain Credential Verification

**Step 1**
```bash
mkdir -p ~/blockchain-labs/lab14 && cd ~/blockchain-labs/lab14
cat > solution.py << 'EOF'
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
EOF
```

**Step 2**
```bash
python3 solution.py
python3 -m py_compile solution.py
```

## Lab 15: Certificate Ledger Command-Line Project

**Step 1**
```bash
mkdir -p ~/blockchain-labs/lab15 && cd ~/blockchain-labs/lab15
cat > solution.py << 'EOF'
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
EOF
```

**Step 2**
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

## Lab 16: Project Quality Report with Five Checks

**Step 1**
```bash
mkdir -p ~/blockchain-labs/lab16 && cd ~/blockchain-labs/lab16
cat > solution.py << 'EOF'
#!/usr/bin/env python3
"""Week 16: test nearby Week 15 project and create a machine-readable QA report."""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--project',type=Path)
p.add_argument('--report',type=Path,default=Path('week16_quality_report.json'))
a=p.parse_args()
project=a.project
if project is None:
    matches=sorted(Path(__file__).resolve().parent.parent.glob('Week_15_*/lab.py'))
    if not matches:raise SystemExit('Missing Week 15 lab.py; use --project /path/to/lab.py')
    project=matches[0]
checks=[]
for tag,command,expected in [
   ('built-in demo',[sys.executable,str(project),'demo'],'PASS:'),
   ('issuer decision',[sys.executable,str(project),'demo'],'ISSUED STATUS: ISSUED'),
   ('revocation',[sys.executable,str(project),'demo'],'REVOKED STATUS: REVOKED'),
   ('tamper detection',[sys.executable,str(project),'demo'],'AFTER TAMPERING: (False,')]:
    result=subprocess.run(command,text=True,capture_output=True,timeout=20)
    ok=result.returncode==0 and expected in result.stdout
    checks.append({'check':tag,'passed':ok,'evidence':expected})
    print(('PASS' if ok else 'FAIL')+': '+tag)
# New acceptance test: unknown synthetic certificate must not be found.
with tempfile.TemporaryDirectory(prefix='blockchain_week16_') as work:
    temp_file=Path(work)/'unknown_certificate_test.json'
    created=subprocess.run([sys.executable,str(project),'init','--file',str(temp_file)],text=True,capture_output=True,timeout=20)
    checked=subprocess.run([sys.executable,str(project),'verify','NO-SUCH-ID','--file',str(temp_file)],text=True,capture_output=True,timeout=20) if created.returncode==0 else None
    ok=(created.returncode==0 and checked is not None and checked.returncode==0 and 'NOT FOUND' in checked.stdout)
    checks.append({'check':'unknown certificate','passed':ok,'evidence':'NOT FOUND'})
    print(('PASS' if ok else 'FAIL')+': unknown certificate')
report={'project':str(project),'automated_checks':checks,
        'manual_review_required':['real identity verification','privacy','stakeholder requirements','design justification','accessibility']}
a.report.write_text(json.dumps(report,indent=2),encoding='utf-8')
print('REPORT:',a.report)
print('AUTOMATED PASS RATE:',sum(c['passed'] for c in checks),'/',len(checks))
if not all(c['passed'] for c in checks):raise SystemExit(1)
print('PASS: educational project checks passed; manual rubric review still required.')
EOF
```

**Step 2**
```bash
python3 solution.py --project ../lab15/solution.py
cat week16_quality_report.json
python3 solution.py --project ../lab15/solution.py --report final_quality.json
python3 -m json.tool final_quality.json | head -n 65
```
