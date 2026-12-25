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
