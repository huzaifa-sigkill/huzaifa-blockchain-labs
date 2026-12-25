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
