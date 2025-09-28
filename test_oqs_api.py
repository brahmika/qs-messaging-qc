#!/usr/bin/env python3
import oqs

print("🔍 Testing OQS Core Functionality...")

try:
    # Test what we actually need
    kem = oqs.KeyEncapsulation("Kyber768")
    public_key = kem.generate_keypair()
    ciphertext, shared_secret = kem.encap_secret(public_key)
    shared_secret2 = kem.decap_secret(ciphertext)
    
    if shared_secret == shared_secret2:
        print("✅ OQS is working perfectly!")
    else:
        print("❌ OQS has issues")
        
except Exception as e:
    print(f"❌ OQS failed: {e}")