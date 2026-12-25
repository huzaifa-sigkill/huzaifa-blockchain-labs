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
