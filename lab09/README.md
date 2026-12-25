# Lab 09: Digital Signatures with OpenSSL

**Name:** Huzaifa Arif  
**Registration No:** 132251129  
**Course:** Introduction to Blockchain

## Summary

The script creates a temporary 2048-bit RSA key pair, signs a sample certificate message and verifies it with the public key. It then edits the message and verifies again.

**Extension:** The `--message` option allows any sample text to be signed.

## Commands

```bash
openssl version
python3 solution.py
python3 solution.py --message "College-A issued MOCK-2026-005"
python3 -m py_compile solution.py
```

## Results

| Message | Original | After editing |
|---|---|---|
| University issued certificate C-777 | Verified OK | Verification failure |
| College-A issued MOCK-2026-005 | Verified OK | Verification failure |

## Terminal output

Output of a test run on Linux. The full text is also in [output.txt](output.txt), and the code is in [solution.py](solution.py).

```text
$ openssl version
OpenSSL 3.0.13 30 Jan 2024 (Library: OpenSSL 3.0.13 30 Jan 2024)
$ python3 solution.py
ORIGINAL MESSAGE: University issued certificate C-777
VALID SIGNATURE: Verified OK
CHANGED MESSAGE VERIFICATION: Verification failure
PASS: a real cryptographic signature verified; editing the message broke it.
Keys were temporary. For real keys, use appropriate key management; NEVER share a private key.
$ python3 solution.py --message "College-A issued MOCK-2026-005"
ORIGINAL MESSAGE: College-A issued MOCK-2026-005
VALID SIGNATURE: Verified OK
CHANGED MESSAGE VERIFICATION: Verification failure
PASS: a real cryptographic signature verified; editing the message broke it.
Keys were temporary. For real keys, use appropriate key management; NEVER share a private key.
$ python3 -m py_compile solution.py
```

## Kali Linux screenshots

Code and output (the last two lines of the second run are below the visible area):

![Lab 09 Kali screenshot 1](kali_screenshot_1.png)

## Viva

**Q1. Can the public key create a signature?**

No. Signing needs the private key. The public key can only check a signature.

**Q2. Does a valid signature prove that a real university issued the certificate?**

No. It proves that the holder of a certain private key signed it. Who owns that key has to be established separately.

**Q3. Why must a public key be linked to an identity?**

An attacker can make a key pair, sign a fake certificate and hand over the matching public key. Verification would succeed, so we need a trusted source for the key.

**Q4. What does a signature add to a plain hash?**

A hash shows that data changed. A signature also shows that the holder of the private key approved that exact data.

**Q5. Why are the keys kept in a temporary folder?**

They are needed only for the demonstration, and deleting them avoids leaving a private key on the disk.
