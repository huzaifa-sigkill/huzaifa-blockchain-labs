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
