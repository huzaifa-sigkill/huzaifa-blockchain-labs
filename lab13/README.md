# Lab 13: Merkle Benchmark, Storage and Privacy

**Name:** Huzaifa Arif  
**Registration No:** 132251129  
**Course:** Introduction to Blockchain

## Summary

The script measures how long this computer takes to build a Merkle root for different numbers of records, and compares the storage needed for all hashes with one root.

**Extension:** The `--series` option adds a size of 5,000 and saves all four results in a CSV file.

## Commands

```bash
python3 solution.py --items 100
python3 solution.py --items 2000
python3 solution.py --items 10000
python3 solution.py --series --csv my_measurements.csv
head -n 5 my_measurements.csv
```

## Results

| Records | All hashes (bytes) | Root (bytes) | Merkle time (s) |
|---|---|---|---|
| 100 | 3200 | 32 | 0.000101 |
| 2000 | 64000 | 32 | 0.001941 |
| 5000 | 160000 | 32 | 0.005141 |
| 10000 | 320000 | 32 | 0.010615 |

## Terminal output

Output of a test run on Linux. The full text is also in [output.txt](output.txt), and the code is in [solution.py](solution.py).

```text
$ python3 solution.py --items 100
INPUT RECORDS: 100
individual digests: 100 x 32 raw bytes = 3,200 bytes
one Merkle root: 32 raw bytes
Merkle root: cf4cf4a2be501ab3afa0afcb6c2dfbcadadd90115adce8f47f21f7b83bf864ba
LOCAL SHA throughput: 1,162,791 records/s
LOCAL Merkle computation: 0.0001 seconds
PRIVACY: plain SHA-256 of guessable IDs is NOT sufficient anonymization.
PASS: local benchmark, not a real blockchain TPS measurement.
$ python3 solution.py --items 2000
INPUT RECORDS: 2000
individual digests: 2000 x 32 raw bytes = 64,000 bytes
one Merkle root: 32 raw bytes
Merkle root: a228a6fb48f963e024433d4d5b46f38a77bdc4ae0b36fa120067db68ea273955
LOCAL SHA throughput: 2,222,222 records/s
LOCAL Merkle computation: 0.0015 seconds
PRIVACY: plain SHA-256 of guessable IDs is NOT sufficient anonymization.
PASS: local benchmark, not a real blockchain TPS measurement.
$ python3 solution.py --items 10000
INPUT RECORDS: 10000
individual digests: 10000 x 32 raw bytes = 320,000 bytes
one Merkle root: 32 raw bytes
Merkle root: 5032f81d67251627daecd5ba04c811e7611bc00de031931c09dde94018912f5c
LOCAL SHA throughput: 2,327,747 records/s
LOCAL Merkle computation: 0.0070 seconds
PRIVACY: plain SHA-256 of guessable IDs is NOT sufficient anonymization.
PASS: local benchmark, not a real blockchain TPS measurement.
$ python3 solution.py --series --csv my_measurements.csv
ITEMS: 100 ROOT: cf4cf4a2be501ab3 MERKLE_SECONDS: 0.000101
ITEMS: 2000 ROOT: a228a6fb48f963e0 MERKLE_SECONDS: 0.001941
ITEMS: 5000 ROOT: bb523fa14ae607f3 MERKLE_SECONDS: 0.005141
ITEMS: 10000 ROOT: 5032f81d67251627 MERKLE_SECONDS: 0.010615
CSV FOR GRAPH: my_measurements.csv
PRIVACY: plain SHA-256 of guessable IDs is NOT sufficient anonymization.
PASS: local benchmark, not a real blockchain TPS measurement.
$ head -n 5 my_measurements.csv
items,individual_bytes,root_bytes,hash_seconds,merkle_seconds,root
100,3200,32,7.1e-05,0.000101,cf4cf4a2be501ab3afa0afcb6c2dfbcadadd90115adce8f47f21f7b83bf864ba
2000,64000,32,0.001063,0.001941,a228a6fb48f963e024433d4d5b46f38a77bdc4ae0b36fa120067db68ea273955
5000,160000,32,0.00389,0.005141,bb523fa14ae607f3f7781870477683b5a0ca27565270df3fab801b74fde1a0c9
10000,320000,32,0.005319,0.010615,5032f81d67251627daecd5ba04c811e7611bc00de031931c09dde94018912f5c
```

## Viva

**Q1. What is the data availability problem?**

A root can confirm that data matches, but it cannot recreate the data. The records and proofs still have to be available to whoever checks them.

**Q2. How can the hash of a student ID leak information?**

IDs follow a small, guessable pattern. An attacker can hash every possible ID and compare the results.

**Q3. What limits the throughput of a real blockchain?**

Consensus, block size, execution cost, network speed, hardware and protocol rules. Hashing speed on one computer is only a small part.

**Q4. How much space does the root save for 2,000 records?**

All hashes take 2,000 x 32 = 64,000 bytes, while the root is always 32 bytes.

**Q5. Why do the timings change between runs?**

They depend on the processor, other running programs and the Python version. The roots stay the same because the input is the same.
