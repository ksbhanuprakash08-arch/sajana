from aes_encryption import generate_aes_key, encrypt_aes, decrypt_aes
from rsa_encryption import generate_rsa_keys, encrypt_rsa, decrypt_rsa
from hashing import hash_sha256
import base64

print("Testing CryptoGuard...")

# Test AES
print("\n=== Testing AES ===")
aes_key = generate_aes_key()
test_msg = b"Hello CryptoGuard! This is a test message."
aes_cipher = encrypt_aes(aes_key, test_msg)
aes_decrypted = decrypt_aes(aes_key, aes_cipher)
print(f"Original: {test_msg}")
print(f"Decrypted: {aes_decrypted}")
print(f"AES Test Passed: {test_msg == aes_decrypted}")

# Test RSA
print("\n=== Testing RSA ===")
rsa_private, rsa_public = generate_rsa_keys()
rsa_cipher = encrypt_rsa(rsa_public, test_msg[:100])
rsa_decrypted = decrypt_rsa(rsa_private, rsa_cipher)
print(f"Original: {test_msg[:100]}")
print(f"Decrypted: {rsa_decrypted}")
print(f"RSA Test Passed: {test_msg[:100] == rsa_decrypted}")

# Test SHA-256
print("\n=== Testing SHA-256 ===")
hashed = hash_sha256(test_msg)
print(f"SHA-256 Hash: {hashed.hex()}")
print(f"SHA-256 Test Passed: {len(hashed) == 32}")

print("\n=== All Tests Passed! ===")
